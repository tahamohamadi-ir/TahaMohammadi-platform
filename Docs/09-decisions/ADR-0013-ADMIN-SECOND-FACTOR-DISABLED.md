# ADR-0013 — The admin second factor is disabled

Status: Accepted

Date: 2026-12-05

## Context

Until this decision the platform enforced a TOTP second factor on every
privileged surface:

- `apps.api.admin_common._require_admin_otp` demanded a verified OTP session on
  every `/api/v1/admin/*` endpoint, answering `403 OTP_REQUIRED` otherwise.
- `apps.api.admin_api.auth_login` refused a password-only sign-in with
  `401 AUTH_FAILED` whenever the account had a confirmed `TOTPDevice`, and
  accepted a TOTP code or a one-shot recovery code in `otpToken`.
- `apps.security.mfa.MFAEnforcementMiddleware` pushed staff without a device to
  enrollment and staff without a verified session back to `/staff/login/`.
- `apps.security.decorators.staff_otp_required`, the inline guard in
  `apps.content.admin_api._require_admin_session` and
  `AdminOpenAPIGateMiddleware` each repeated the same condition.

Two problems came out of this in practice.

The first is operational. The owner was locked out of `https://tahamohamadi.ir/admin/`
because the production account carries a confirmed `TOTPDevice` and the
authenticator was not available. Nothing short of database access on the
production host could clear it.

The second is a defect in how the lockout presented itself. The admin SPA
treated *every* `AUTH_FAILED` as "a code is required"
(`isMfaRequiredError` matched the code string alone), because the backend
returns the same `AUTH_FAILED` for a wrong password and for a missing second
factor. A mistyped password therefore produced "Enter your authenticator code
or recovery code.", which is the wrong diagnosis and sends the operator looking
for an authenticator they may not need.

The repository rule in `Back-End/AGENTS.md` ("Keep CSRF, MFA, rate/abuse
controls, validation, sanitization, and audit behavior intact") makes removing
MFA a decision the owner has to take rather than an implementation choice. The
owner took it on 2026-12-05.

## Decision

The second factor is **not enforced anywhere**. A correct password is the whole
admin login, for both the SPA API and the Django `/staff/` HTML.

The enrollment machinery is **kept, not deleted**:

- `django_otp`, `django_otp.plugins.otp_totp` and `OTPMiddleware` stay
  installed; the `TOTPDevice` and `RecoveryCode` tables and their rows are
  untouched.
- `/api/v1/admin/auth/mfa/*` and `/staff/account/two-factor/` still enroll,
  confirm, regenerate and disable devices.
- `LoginIn.otpToken` is still accepted on the wire and ignored.
  `AdminUserOut.mfaEnrolled` still reports a real device;
  `AdminUserOut.otpVerified` is now always `false`.
- `OTP_REQUIRED` stays in the error registry as a reserved string that no
  endpoint returns.

So the admin OpenAPI surface is **byte-identical** before and after: no path,
schema or field was added or removed.

What is explicitly *not* weakened: CSRF on every mutation, the authenticated
staff check, the ADR-0012 member-session boundary (`member_session` still never
reaches a staff surface — that check was moved out of the second-factor branch
of `MFAEnforcementMiddleware` and kept), login rate limiting, and the audit log.

## Consequences

Accepted risk: a leaked or guessed staff password is now sufficient for full
admin access, including publication and member data. The owner accepts this in
exchange for not being lockable out of their own platform. Mitigations that
remain are a strong unique password, the same-origin session topology, rate
limiting and the audit log.

Also accepted: a password-only staff session can now open
`/staff/account/two-factor/`. The TOTP secret itself is still not re-readable,
because the QR view only ever serves a pending (unconfirmed) device.

Restoring the requirement is deliberately a small, local change:

1. Put the TOTP branch back in `apps.api.admin_api.auth_login`.
2. Restore the `otp_device` condition in
   `apps.api.admin_common._require_admin_otp`,
   `apps.security.decorators.staff_otp_required`,
   `apps.content.admin_api._require_admin_session` and
   `AdminOpenAPIGateMiddleware._allowed`.
3. Restore the TOTP branch in `apps.security.mfa.MFAEnforcementMiddleware`
   (git history for that file) and the `clean` body of
   `apps.security.forms.OTPLoginForm`.
4. Re-render the SPA sign-in field in `Front-End/admin-panel/src/pages/SignInPage.tsx`.

Each step has a regression test that asserts the current, permissive behaviour
and names the date, so re-enabling shows up as a deliberate test change rather
than a silent one.

## Follow-up the owner still has to do

This decision does not by itself unlock production. The running container keeps
enforcing TOTP until this change is deployed. Until then the only way in is to
remove the confirmed device for the account directly on the production host:

```
python manage.py shell -c "from django_otp.plugins.otp_totp.models import TOTPDevice; TOTPDevice.objects.filter(user__email='<owner-email>').delete()"
```

That requires SSH to the production host, which `PROJECT-STATUS.md` records as
not authenticating on 2026-10-23.
