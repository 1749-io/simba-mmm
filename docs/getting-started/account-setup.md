# Account Setup --- Registration, Plans, and Project Configuration

This guide covers everything you need to get your account up and running: creating your account, understanding the available plans, and configuring your project.

---

## Creating Your Account

### Sign Up

1. [Start free](https://demo.simba-mmm.com/users/signup): enter your email address and create a password, or sign up with **Google** or **Microsoft**. No credit card is required. Prefer a walkthrough first? [Book a demo](https://calendly.com/niall-oulton).
2. If you signed up with email and password, confirm your email. New accounts wait for approval after sign-up.
3. Sign in after you receive the approval email. Your Default Project already holds a **sample model fitted on synthetic data**, so you can read results, run the optimizer and [connect an AI assistant](../integrations/try-the-mcp.md) before you upload anything.
4. Upload your own data when you are ready and start modeling.

### The Free Trial

Every new account starts with a **28-day free trial**. During this period, you have access to Simba’s core features so you can evaluate it with your own data. No credit card is required to begin.

The trial includes:

- Data upload and the [Data Validator](../data/data-validation.md)
- Model configuration with [smart defaults](../core-concepts/priors-and-distributions.md)
- Model fitting and results interpretation
- [Budget optimization](../core-concepts/budget-optimization.md)
- [Scenario planning](../core-concepts/saturation-curves.md)
- [VAR modeling](../core-concepts/var-modeling.md)

At the end of your trial, you can choose a plan to continue. Your data and model configurations are preserved when you upgrade.

---

## Plans

Simba offers straightforward monthly plans (all prices in USD). Visit [getsimba.ai/plans](https://getsimba.ai/plans/) or contact **info@1749.io** to get started.

### Platform ($2,000 / month)

- Includes 1 user ($250 / month per additional user)
- Full platform access: Data Validator, Data Pipelines, MMM and VAR modeling, Budget Optimizer, Scenario Planner, Portfolios, Experiments, and Campaigns
- Multi-project support and team collaboration

### Platform + AI Agent MCP ($2,500 / month)

- Includes 1 user ($250 / month per additional user)
- Everything in Platform, plus Simba MCP Server access, scoped API keys, OAuth connected apps, Studies, and evaluation workflows

### Custom Models & Enterprise

- Custom Bayesian model development and validation by our team of **PhD statisticians**
- Full platform access plus strategic consultation, dedicated onboarding, and custom SLAs

---

## Project Organization

A **project** organizes your models, portfolios, and studies inside Simba.

### Managing Projects

1. Open **Model Warehouse** and use the project switcher to switch between projects or create a new project.
2. Each project is **access-isolated** so only the project owner and explicitly shared team members can read or edit models in that project.
3. Model-level settings such as currency, KPI type, and date format are configured during model setup in the Model Warehouse wizard.

---

## Account Security & Profile

Account settings live under **Profile** (accessible from the top-right user menu), organized into tabs: **Password**, **2FA**, **Sign-in methods**, **API Keys**, **Connected apps**, **Notifications**, **Subscription**, and **Activity**.

### Two-Factor Authentication (2FA)

For additional account security, the platform supports two-factor authentication. To enable 2FA:

1. Go to **Profile > 2FA**.
2. Click **Enable Two-Factor Authentication**.
3. Scan the QR code with your authenticator app (Google Authenticator, Authy, 1Password, or similar).
4. Enter the verification code to confirm setup.

Once enabled, you will need to provide a code from your authenticator app each time you log in.

### Single Sign-On (SSO)

The platform supports sign-in via **Google** and **Microsoft** accounts.

- **New to the platform?** Signing in with Google or Microsoft creates your account; no password is needed. If your provider has not verified your email address, we send a confirmation link first.
- **Already have an account?** Connect a provider to it yourself: go to **Profile > Sign-in methods** and click **Link** next to Google or Microsoft. If you sign in with a provider whose email matches an existing account instead, we email that address a link to connect the provider; nothing is connected until you click it.
- One provider can be connected per account. **Unlink** it from the same tab at any time, as long as the account has a password.
- If two-factor authentication is on, you enter your authenticator code after signing in with a provider too.

For full details on the platform’s security practices, see [Security and Compliance](../security/README.md).

---

## Billing & Subscription

- View your current plan, trial status, and usage meters in **Profile > Subscription**, and historical activity in **Profile > Activity**.
- For upgrades, billing changes, invoices, or additional user seats, email **info@1749.io**.

---

## Troubleshooting

| Issue | Solution |
|---|---|
| Did not receive verification email | Check your spam folder. If not found, click "Resend verification" on the login page. |
| Trial expired before evaluation was complete | [Open a GitHub issue](https://github.com/1749-io/simba-mmm/issues) or email **info@1749.io** to discuss an extension. |
| Need to transfer project ownership | [Open a GitHub issue](https://github.com/1749-io/simba-mmm/issues) or email **info@1749.io**. |

---

## Next Steps

- [Quick Start Guide](./quick-start-guide.md): Build your first model.
- [Platform Overview](./platform-overview.md): Learn the interface.
- [Data Requirements](../data/data-requirements.md): Prepare your data for upload.
- [Security and Compliance](../security/README.md): Detailed security documentation.

For any account-related questions, [open a GitHub issue](https://github.com/1749-io/simba-mmm/issues) or email **info@1749.io**.
