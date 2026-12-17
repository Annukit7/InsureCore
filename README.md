# InsureCore — Enterprise Insurance Management Platform

A working educational insurance workflow demo with customer registration/sign-in, role-based dashboards, products, quote calculation, policy issuance, claims, review decisions, appeals, renewals, endorsements, analytics and audit events.

## Quick start (Mac / Windows / Linux)

Requirements: Node.js 20+ and npm.

```bash
cd InsureCore
cp .env.example .env
npm install
npm start
```

Open http://localhost:10000. The default demo store is persisted in `data/store.json`; no database service or API key is required for the quick demo. `npm run seed` resets demo data.

## Demo accounts

| Role | Email | Password |
|---|---|---|
| Admin | admin@insurecore.demo | Admin@123 |
| Agent | agent@insurecore.demo | Agent@123 |
| Underwriter | underwriter@insurecore.demo | Under@123 |
| Customer | customer@insurecore.demo | Customer@123 |

New signups are customer accounts. Admin/agent/underwriter roles are seeded for demonstration; public signup cannot self-assign privileged roles.

## Main workflows

1. Sign in as customer; create a quote from Products.
2. Sign in as agent or admin; convert a quote into a policy from Quotes.
3. Sign in as customer; submit a claim against an active policy.
4. Sign in as underwriter; move claim through review, approve/reject and settle.
5. Sign in as customer; appeal a rejected claim, request renewal or submit an endorsement.
6. Use Analytics and Operations with admin/underwriter/agent accounts.

## Deployment on Render

Create a **Web Service** from this repository.
- Runtime: Node
- Build command: `npm install`
- Start command: `npm start`
- Add environment variables: `NODE_ENV=production`, `JWT_SECRET` (long random value), and optionally `DATABASE_URL` for PostgreSQL.

The app listens on `process.env.PORT`. For persistent production data, configure PostgreSQL using `DATABASE_URL`; without it, the JSON demo store is suitable only for local/demo use because ephemeral hosting files can be lost on redeploy/restart. The included PostgreSQL adapter stores the application state in a JSONB record. For a regulated production system, replace this demo persistence adapter with normalized tables, migrations, transaction boundaries, object storage and a security/compliance review.

## API overview

- `GET /api/health`
- `POST /api/auth/signup`, `POST /api/auth/signin`, `GET /api/auth/me`, `POST /api/auth/signout`
- `GET /api/dashboard`, `GET /api/products`
- `POST/GET /api/quotes`, `POST /api/policies/issue`, `GET /api/policies`
- `POST/GET /api/claims`, `PATCH /api/claims/:id/status`, `POST /api/claims/:id/appeal`
- `POST /api/renewals`, `POST /api/endorsements`
- `GET /api/analytics`, `GET /api/operations`

All protected endpoints use bearer JWT authentication. Authorization and business transitions are enforced server-side. This is a synthetic educational demo, not an insurance underwriting or payment system.

## Important limitations

- Document evidence is represented by sample metadata; real file upload/storage is not implemented.
- Settlement is a demo ledger record; no real money is transferred.
- Email/SMS, identity verification and payment integrations are not connected to external providers.
- Audit events are application-level records in the demo store, not a tamper-proof compliance ledger.
- The included PostgreSQL mode is a persistence bridge, not the normalized relational schema required for production.

## Developer

Ankit Kumar · [GitHub](https://github.com/Annukit7) · [LinkedIn](https://www.linkedin.com/in/ankit-kumar-649815269) · [LeetCode](https://leetcode.com/u/Ankit07GOD/)

To use your real profile picture, add `public/assets/ankit.jpg` and update the `.dev-photo` element in `public/app.js` to an `<img>` element. The current avatar is a placeholder because no profile photo was attached to this project request.
