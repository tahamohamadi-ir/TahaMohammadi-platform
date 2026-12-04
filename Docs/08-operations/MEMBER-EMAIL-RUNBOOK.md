# Member Email Runbook

Account mail for the member system (ADR-0012): address verification, password
reset and email change. Until this is set up on the production server,
registration answers `503 EMAIL_UNAVAILABLE` and creates nothing — no user, no
account, no token. Nothing else in the site or the admin depends on it.

The owner performs every step here. It needs shell access to the production
server, which the deploy workflows do not expose.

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

## 2. Pick a sender

The From domain is `tahamohamadi.ir`, so the provider must be allowed to send
for that domain, otherwise verification mail lands in spam or is rejected.
Whichever provider is chosen, three DNS records decide deliverability:

- **SPF** — one `TXT` record on `tahamohamadi.ir` that includes the provider.
  One SPF record only; a second one invalidates both.
- **DKIM** — the `CNAME` or `TXT` records the provider gives, usually on a
  selector such as `s1._domainkey.tahamohamadi.ir`.
- **DMARC** — `TXT` on `_dmarc.tahamohamadi.ir`, starting at `p=none` and
  tightened once the provider's dashboard shows mail passing.

Transactional providers (Mailgun, Postmark, Brevo, Zoho) hand over a host,
username and password after domain verification. A mailbox provider's SMTP
works too, but shared mailbox credentials on a public server are worth avoiding.

## 3. Check what production has now

The stack already runs a `mailpit` container. If `EMAIL_HOST` points at it,
Django believes mail was sent and the message stops in mailpit's inbox — the
member never receives anything, and the API answers 200. That failure is
silent, which makes this check worth running first.

```powershell
ssh deploy@<server> "grep -E '^(EMAIL_|DEFAULT_FROM_EMAIL)' /home/deploy/.env.prod || echo 'no mail variables set'"
```

Then confirm the running container actually receives them. The compose file
lives on the server (`/home/deploy/prod/docker-compose.prod.yml`), and a
variable only reaches Django if that file passes it to the `cms` service:

```powershell
ssh deploy@<server> "docker exec taha-cms-prod-cms-1 printenv | grep -E '^(EMAIL_|DEFAULT_FROM_EMAIL)' || echo 'cms container has no mail variables'"
```

If the first command shows the variables and the second does not, the compose
file is not passing them through: give the `cms` service an
`env_file: ../.env.prod` entry (or add the keys to its `environment:` block),
then recreate it as in step 5.

## 4. Set the variables

`/home/deploy/.env.prod` is the stack's single env file and is not in any
repository. Back it up before editing, and keep one `KEY=value` line per
variable — the deploy script rewrites `*_RELEASE_ID` lines in this file, so
stray duplicates are worth avoiding.

```powershell
ssh deploy@<server> "cp /home/deploy/.env.prod /home/deploy/.env.prod.bak-$(Get-Date -UFormat %Y%m%dT%H%M%SZ)"
```

Then edit it (`nano /home/deploy/.env.prod`) so it carries exactly these lines,
with the provider's own values:

```
EMAIL_HOST=smtp.example-provider.com
EMAIL_PORT=587
EMAIL_HOST_USER=<provider username>
EMAIL_HOST_PASSWORD=<provider password or API key>
EMAIL_USE_TLS=true
DEFAULT_FROM_EMAIL=noreply@tahamohamadi.ir
```

The password is a production secret: it belongs in this file only. Never commit
it, and do not paste it into a repository, an issue or a chat.

## 5. Apply it

Environment changes only reach Django when the container is recreated. This
touches the `cms` service alone; `web`, `admin`, `db`, `mailpit` and Caddy are
left as they are.

```powershell
ssh deploy@<server> "cd /home/deploy/prod && docker compose -p taha-cms-prod --env-file /home/deploy/.env.prod -f docker-compose.prod.yml up -d --force-recreate cms"
```

Running **Deploy backend and admin** from the public-site repository's Actions
tab also recreates `cms` and picks the new values up.

## 6. Verify

Send one real message from the container, to an address that is yours:

```powershell
ssh deploy@<server> "docker exec taha-cms-prod-cms-1 python manage.py shell -c \"from django.core.mail import send_mail; send_mail('Member mail check', 'If this arrives, account mail works.', None, ['you@example.com'], fail_silently=False)\""
```

It either arrives or raises, and the exception names the cause. Check the inbox
*and* the spam folder — a message in spam means the DNS records in step 2 are
not finished.

Then the real path, once: create an account at
`https://tahamohamadi.ir/fa/account/register/` with an address you control. A
200 with the verification mail in your inbox means the system is live. A 503
means Django still has no usable host — repeat step 3.

Afterwards you can remove the test account from the admin (Members → the
account → close), or leave it; closing is irreversible.

## 7. If something is wrong

| Symptom | Cause | Fix |
| --- | --- | --- |
| Registration answers 503 | `EMAIL_HOST` empty, or the send raised | Steps 3–5; read `docker logs taha-cms-prod-cms-1` for the `membership mail … failed to send` line, which names the exception type |
| Registration answers 200, no mail arrives | `EMAIL_HOST` points at `mailpit` | Point it at the real provider (step 4) |
| Mail arrives in spam | SPF/DKIM/DMARC incomplete | Step 2 |
| Mail arrives but the link 404s | `MEMBER_ACCOUNT_BASE_URL` wrong | It defaults to `https://tahamohamadi.ir`; set it only to override |
| Provider rejects the From address | Domain not verified with the provider | Finish the provider's domain verification, or set `DEFAULT_FROM_EMAIL` to an address it accepts |

Registration can also be closed deliberately: `MEMBER_REGISTRATION_OPEN=false`
in the same env file makes the endpoint refuse new accounts while sign-in,
progress sync and the admin keep working.

## Related

- Decision: `Docs/09-decisions/ADR-0012-MEMBER-ACCOUNTS-AND-LEARNING-MEMBERSHIP.md`
- Contract: `Docs/03-contracts/MEMBERSHIP-CONTRACT.md`
- Deploy: `Front-End/public-site/deploy/README.md`
