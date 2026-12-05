<a id="try-the-mcp-from-sign-up-to-a-first-answer-in-five-minutes"></a>

# Connect an assistant and ask your first question

After your account is approved, you can connect an AI assistant to your measurement platform and ask it about the **sample model fitted on synthetic data**. For client-specific instructions, see [Connect via MCP](./simba-mcp.md).

## 1. Start free

1. Go to [demo.simba-mmm.com/users/signup](https://demo.simba-mmm.com/users/signup). Enter your email address and a password, or sign up with **Google** or **Microsoft**.
2. If you signed up with email and password, confirm your email using the link in your inbox. New accounts wait for approval after sign-up. See [Account setup](../getting-started/account-setup.md#sign-up) for the full flow.
3. Once your account is approved, sign in. Under **Models → Saved Models**, look in your Default Project for **Sample model (synthetic data)**. Its results, curves, optimizer and scenarios all work; the numbers describe a synthetic dataset, and the model says so wherever its name appears.

## 2. Connect an assistant

Open **Profile → Connected apps**. The **Connect an assistant** block at the top has everything a client needs.

- **claude.ai and ChatGPT:** copy the **MCP server URL** (`https://demo.simba-mmm.com/mcp`), paste it into the assistant's connector settings and approve the connection on the platform’s consent screen. The connection then appears in the table below the block. Step by step: [claude.ai](./simba-mcp.md#claudeai-custom-connector-oauth), [ChatGPT](./simba-mcp.md#chatgpt-connector-oauth).
- **Claude Code and Cursor:** create a key on the **API Keys** tab, then add the server to the client's MCP config. Put the key in your client configuration. The example blocks contain a placeholder. Step by step: [Claude Code](./simba-mcp.md#claude-code-key), [Cursor](./simba-mcp.md#cursor-key).

<a id="3-copy-the-set-up-and-test-prompt"></a>

## 3. Ask your first question

With the connector enabled, paste this prompt into a new conversation:

> List the models I can access. If you see **Sample model (synthetic data)**, show me its name. Use read-only tools.

Seeing the sample model confirms the assistant can read your models. If it is missing, check that the connector is enabled, you signed in to the intended account and you are looking in the Default Project. The first OAuth connection starts with read scopes selected.

## Try the full sample workflow

Under the connection options, **Set-up and test prompt** has a **Copy prompt** button for a longer exercise. It includes an optimiser run and a scenario. These use planning allowances and create saved runs, so approve the planning permissions and choose to run this exercise when you are ready. Review the prompt before pasting it. It does two things:

1. **Set-up.** It tells the assistant how it is connected (the URL, or the key and config) and asks it to confirm the connection by listing your models, where it should find the sample model.
2. **A six-step workflow on the sample model.** Results (which channels drove revenue, ROI and contribution per channel, fit and convergence), response curves (which channel is nearest saturation, which has headroom), marginal ROI at today's spend, an optimizer run at the current budget, one scenario that moves 10% of the largest channel's spend to the channel with most headroom, and a description of the dataset behind the model.

It ends by asking for a short report: one summary per step with the numbers used, anything a tool refused, quoted as returned, and whether the results and the optimizer agree where they say the same thing.

The prompt is generated for your deployment, so the URL and config in it are already right. Copy it again if the deployment changes.

## What the trial allows

The trial lasts 28 days and includes, per 30 days, 10 model fits, 10 optimizations and 10 scenarios, with one model fitting at a time, and one saved model of your own beside the sample (unsave it to keep a different one). The assistant runs under the same account and the same limits: when a limit is reached, its tool call is refused with the same message you would see in the app. See [Pricing](../pricing/README.md) for the plans.

## Next

- Upload your own data: [Quick Start Guide](../getting-started/quick-start-guide.md).
- Give the assistant more to do: [Run the optimizer from an agent](./optimize-over-mcp.md), [Read model results](./read-model-results.md), [Recurring automation](./automate-with-an-agent.md).
- Prefer a walkthrough with a person? [Book a demo](https://calendly.com/niall-oulton).
