# Member Email Runbook

Account mail for the member system (ADR-0012): address verification, password
reset and email change. Nothing else in the site or the admin depends on it.

**Status: live since 2026-12-05.** Production sends through Brevo's SMTP relay
as `noreply@tahamohamadi.ir`, verified by a real message that reached an inbox.

The owner performs every step here. It needs shell access to the production
server, which the deploy workflows do not expose — see section 3 for the way
round that.

## 1. What the backend reads

`Back-End/config/settings/base.py` reads six environment variables. There is no
mail code path that bypasses them.

| Variable | Default | Meaning |
| --- | --- | --- |
| `EMAIL_HOST` | *(empty)* | SMTP host. **Empty means no mail is attempted at all.** |
| `EMAIL_PORT` | `587` | SMTP port. 587 for STARTTLS, 465 for implicit TLS. |
| `EMAIL_HOST_USER` | *(empty)* | SMTP username. |
| `EMAIL_HOST_PASSWORD` | *(empty)* | SMTP password or API key. |
| `EMAIL_USE_TLS` | `true` | STARTTLS. Set `false` only for a local relay. |
| `DEFAULT_FROM_EMAIL` | `noreply@tahamohamadi.ir` | The From address on every account mail. |

Two behaviours follow from this, and both are deliberate:

- `apps/membership/mailer.py` refuses to pretend. With no `EMAIL_HOST` it raises
  `EmailUnavailable` before touching the database, and the API answers 503.
- A send that fails (bad credentials, DNS, refused connection) is also turned
  into 503, and the half-made account is discarded. The log line names the
  exception type only, never the member's address.

**The one failure these do not catch** is a host that accepts mail and goes
nowhere. The stack runs a `mailpit` container, and until 2026-12-05
`EMAIL_HOST` pointed at it: registration answered 200, Django believed the mail
was sent, and the message stopped in mailpit's inbox. No error anywhere. That is
worse than 503, which at least tells the truth. Section 3 checks for it.

## 2. What production uses now

| | |
| --- | --- |
| Provider | Brevo (transactional SMTP relay) |
| Host / port | `smtp-relay.brevo.com` : 587, STARTTLS |
| From | `noreply@tahamohamadi.ir`, a verified Brevo sender |
| Domain | `tahamohamadi.ir`, authenticated in Brevo, branded subdomain `mail` |
| Server address | `45.195.250.145`, on Brevo's authorized-IP list |

The DNS records live in Cloudflare, all **DNS only** (an orange cloud breaks
CNAME-based DKIM):

| Type | Name | Content |
| --- | --- | --- |
| TXT | `@` | `v=spf1 include:spf.brevo.com -all` |
| TXT | `@` | `brevo-code:<code>` (domain ownership) |
| TXT | `_dmarc` | `v=DMARC1; p=…; sp=…; adkim=r; aspf=r; rua=mailto:…` |
| CNAME | `brevo1._domainkey` | `b1.tahamohamadi-ir.dkim.brevo.com` |
| CNAME | `brevo2._domainkey` | `b2.tahamohamadi-ir.dkim.brevo.com` |
| CNAME | `mail` | `mail-tahamohamadi-ir.brand.brevosend.com` |
| CNAME | `r.mail` | `mail-tahamohamadi-ir.r.brand.brevosend.com` |
| CNAME | `img.mail` | `mail-tahamohamadi-ir.img.brand.brevosend.com` |

Three things about this set are easy to get wrong:

- **One SPF record, ever.** Two of them on the same name invalidate both with a
  `permerror`, which is worse than having none. The `brevo-code` TXT sits on the
  same name, and that is fine — the uniqueness rule is about SPF, not TXT.
- **Relaxed alignment.** `adkim=s; aspf=s` fails for nearly every provider,
  because the return-path lives on a subdomain. `r` is the working setting, and
  the branded `mail` subdomain is what makes SPF align at all.
- **A `*._domainkey` TXT holding `v=DKIM1; p=`** declares every selector
  revoked. An exact record wins over a wildcard in DNS, so Brevo's two selectors
  work anyway — but if a provider ever reports DKIM as failing, suspect this
  first.

## 3. Checking and changing it without shell access

The owner's own network cannot reach the production server: TCP connects and
the SSH banner never arrives, from every address tried. The GitHub runner
reaches the same server with the same key without trouble, so the block is on
the workstation's path, not the server or the key.

`Front-End/public-site/.github/workflows/admin-maintenance.yml` exists for that
reason. It runs over the deploy workflows' SSH path, takes every secret on
stdin, and offers:

| Task | What it does |
| --- | --- |
| `show-status` | staff accounts, which mail variables are set (names only), whether the container receives them, the address the relay sees |
| `set-mail-settings` | writes the `EMAIL_*` block to `.env.prod` and recreates `cms` |
| `send-test-mail` | sends one real message to `ADMIN_EMAIL` with `fail_silently=False` |
| `reset-admin-password` | sets `ADMIN_EMAIL`'s password after Django's validators accept it |
| `reset-mfa` | drops the TOTP devices and recovery codes (lost authenticator) |
| `set-admin-username` | sets the `username` label; sign-in still uses the email |

It is a standing way to change the admin password, so delete the file once the
work it was written for is done.

**A literal value under the `cms` service's `environment:` block in
`/home/deploy/prod/docker-compose.prod.yml` beats `env_file`.** That is how
`EMAIL_HOST` kept pointing at mailpit while `.env.prod` said otherwise.
`set-mail-settings` rewrites each literal to a `${VAR}` reference, backs both
files up first, validates with `docker compose config`, and then fails on
purpose if `EMAIL_HOST` inside the container is not the host just written.

## 4. Changing the provider

1. Create the account, add `tahamohamadi.ir` and authenticate it. Copy the
   provider's records into Cloudflare as **DNS only**, editing the SPF record
   rather than adding a second one.
2. Add a sender for `noreply@tahamohamadi.ir`. There is no mailbox behind that
   address, so this only works once the domain is authenticated — a provider
   that insists on a click-through verification mail cannot be used with it.
3. **Check whether the provider pins senders to an IP allow-list.** Brevo does,
   and refuses with `525 5.7.1 Unauthorized IP address` until the server is on
   it. Settings → Security → Authorized IPs; the *Unauthorized* tab names the
   address that was actually refused, which is the only reliable way to learn
   it.
4. Set `SMTP_HOST`, `SMTP_USER`, `SMTP_PASSWORD` as repository secrets
   (`SMTP_PORT`, `SMTP_USE_TLS` and `MAIL_FROM` have working defaults), run
   `set-mail-settings`, then `send-test-mail`.
5. Delete `SMTP_PASSWORD` from the secrets afterwards. The value lives on in
   `/home/deploy/.env.prod`, mode 600, which is not in any repository.

Use the provider's SMTP key, never the account password, and never an API key —
the API is a separate surface this project does not touch.

## 5. Verifying

`send-test-mail` proves the relay accepted the message. It does not prove
delivery, and the task says so in its own output. Open the inbox *and* the spam
folder. A message in spam means the DNS records are incomplete or the domain has
no sending history yet.

Then the real path, once: create an account at
`https://tahamohamadi.ir/fa/account/register/` with an address you control. A
200 with the verification mail in your inbox means the system is live.

Afterwards you can remove the test account from the admin (Members → the
account → close), or leave it; closing is irreversible.

## 6. If something is wrong

| Symptom | Cause | Fix |
| --- | --- | --- |
| Registration answers 503 | `EMAIL_HOST` empty, or the send raised | `show-status`, then `set-mail-settings`; `docker logs taha-cms-prod-cms-1` has the `membership mail … failed to send` line, which names the exception type |
| Registration answers 200, no mail arrives | `EMAIL_HOST` points at `mailpit` | `set-mail-settings` (section 3) |
| `525 5.7.1 Unauthorized IP address` | The server is not on the provider's allow-list | Section 4, step 3 |
| `SMTPAuthenticationError` otherwise | Wrong key, or the account password used instead of the SMTP key | Regenerate the SMTP key, reset the secret, run `set-mail-settings` |
| Provider rejects the From address | The sender is not verified, or the domain is not authenticated | Section 4, steps 1–2 |
| Mail arrives in spam | SPF/DKIM/DMARC incomplete, or no sending history | Section 2 |
| Mail arrives but the link 404s | `MEMBER_ACCOUNT_BASE_URL` wrong | It defaults to `https://tahamohamadi.ir`; set it only to override |

Registration can also be closed deliberately: `MEMBER_REGISTRATION_OPEN=false`
in the same env file makes the endpoint refuse new accounts while sign-in,
progress sync and the admin keep working.

## Related

- Decision: `Docs/09-decisions/ADR-0012-MEMBER-ACCOUNTS-AND-LEARNING-MEMBERSHIP.md`
- Contract: `Docs/03-contracts/MEMBERSHIP-CONTRACT.md`
- Deploy: `Front-End/public-site/deploy/README.md`
