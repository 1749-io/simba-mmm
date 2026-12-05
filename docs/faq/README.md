# Frequently Asked Questions

> **Unfamiliar with a term?** See the [Glossary](../../resources/glossary.md) for definitions.

## General

### What is marketing mix modeling (MMM)?

Marketing mix modeling is a statistical analysis technique that measures the impact of marketing activities on sales and other business outcomes. Unlike digital attribution (which tracks individual user journeys), MMM uses aggregate time-series data to determine how much each marketing channel contributes to your business results.

The platform uses **Bayesian MMM** built on PyMC by the team behind PyMC-Marketing, providing causal attribution while accounting for saturation effects, adstock (carryover), and configurable seasonality.

→ [Learn more about MMM](../core-concepts/marketing-mix-modeling.md)

<a id="how-is-simba-different-from-other-mmm-tools"></a>

### How is the platform different from other MMM tools?

The platform is built on open-source [PyMC](https://www.pymc.io/) by the team behind [PyMC-Marketing](https://www.pymc-marketing.io/), with **full transparency and no black boxes**. You can inspect every prior, every model parameter, and every assumption behind your results.

Key differentiators:
- **Fully transparent**: inspect the actual Bayesian models driving your ROI
- **No-code interface**: configure complex Bayesian models without writing code
- **Data Validator**: deterministic data quality checks before modeling
- **Scenario planning**: test budget decisions with uncertainty bands before spending
- **Risk-adjusted optimization**: budget allocation that accounts for diminishing returns and carryover

→ [What is Simba?](../getting-started/what-is-simba.md)

For a comparison against a specific tool, [talk to us](https://getsimba.ai).

<a id="who-is-simba-for"></a>

### Who is the platform for?

The platform is built for:
- **Brand marketers** who need to measure and optimize marketing ROI
- **Marketing agencies** managing multiple client accounts and brands
- **Data and analytics teams** who want rigorous statistical modeling without the coding overhead
- **CMOs and marketing leaders** who need transparent, defensible measurement

→ [Use Cases](../use-cases/README.md)

## Getting Started

### Do I need coding or statistics experience?

No. The platform’s interface lets you configure Bayesian models, set priors, and run optimizations without writing any code. **Smart defaults** and the **Data Validator** guide you through the process, so you can build reliable models even if you're new to marketing science.

For teams that want deeper statistical control, the platform exposes all model parameters for fine-tuning.

→ [Quick Start Guide](../getting-started/quick-start-guide.md)

### What data do I need to get started?

At minimum, you need:
- A **target KPI** time series (e.g., weekly revenue or conversions)
- **Media spend or activity data** for each channel you want to measure
- At least **1 year of weekly data** (2+ years recommended)

→ [Data Requirements](../data/data-requirements.md)

<a id="can-i-try-simba-before-committing"></a>

### Can I try the platform before committing?

Yes. The platform offers a **28-day free trial**: sign up, confirm your email, and sign in once your account is approved. Every trial account starts with a sample model fitted on synthetic data, so you can explore results, the optimizer, and the [MCP integration](../integrations/try-the-mcp.md) before uploading your own data. The trial includes 10 model fits, 10 optimizations, and 10 scenarios per 30 days, and 1 saved model of your own beside the sample.

→ [Start free](https://demo.simba-mmm.com/users/signup) · [Book a demo](https://calendly.com/niall-oulton)

## Platform & Technical

### What is Bayesian modeling and why does it matter?

Bayesian modeling is a statistical approach that combines observed data with prior knowledge to produce probability distributions over possible outcomes — rather than single-point estimates. This means you get:

- **Uncertainty quantification** — know how confident you should be in each result
- **Domain knowledge integration** — encode what you know about your business into the model
- **Better performance with limited data** — priors help stabilize estimates when data is sparse

→ [Bayesian Modeling Explained](../core-concepts/bayesian-modeling.md)

### What is PyMC-Marketing, and how does Simba relate to it?

PyMC-Marketing is the leading open-source Python library for Bayesian marketing analytics. Simba is built on **PyMC** by the team behind PyMC-Marketing; Simba runs its own PyMC modeling engine and does not import PyMC-Marketing, while sharing the same statistical conventions:

- The modeling methodology is **open-source and peer-reviewed**
- Models use transparent priors, adstock, saturation, and lift tests as likelihood observations
- There is **no black box**: every parameter and assumption is inspectable
- Full **scientific rigor** backed by decades of Bayesian statistics research

→ [PyMC-Marketing and the platform](../../resources/pymc-marketing.md)

### How does the Data Validator work?

After uploading a CSV, click **Run Data Validator** to run 8 deterministic check modules (34 checks) in seconds. It reports ranked issues and actionable fixes to inspect before modeling. Uploading alone does not run validation, and its findings do not certify that the data is suitable for causal inference.

→ [Data Validator Guide](../platform-guide/data-auditor.md)

<a id="what-channels-does-simba-support"></a>

### What channels does the platform support?

The platform can model any marketing channel where you have time-series data: TV, digital display, paid social, paid search, OOH, video, audio/radio, email, print, and affiliate marketing.

→ [Supported Channels](../data/supported-channels.md)

## Security & Privacy

### How secure is my marketing data?

Your data is encrypted at rest and in transit using industry-standard protocols, and access is isolated per project: only the owner and the team it is shared with can read it.

→ [Security Overview](../security/README.md)

<a id="is-simba-gdpr-compliant"></a>

### Is the platform GDPR compliant?

Yes. The platform is compliant with applicable data protection regulations. We practice strict data minimization and work with aggregated marketing data only --- no personally identifiable information is required.

→ [Security Overview](../security/README.md)

### Where is my data stored?

Your data is stored encrypted, with access isolated per project. Enterprise customers can discuss custom hosting arrangements for specific data residency requirements.

→ [Security Overview](../security/README.md)

## Pricing & Plans

### What plans are available?

Simba offers **Platform** ($2,000/month), **Platform + AI Agent MCP** ($2,500/month), each including 1 user ($250/month per additional user, USD), plus **Custom Models & Enterprise** for teams wanting bespoke model development or custom SLAs.

→ [Pricing & Plans](../pricing/README.md)

### Is there a free trial?

Yes, a 28-day free trial with core platform access, 1 saved model of your own (the sample model does not count), 10 model fits, 10 optimizations, and 10 scenarios per 30 days. No credit card or setup fees.

### Can I cancel anytime?

Yes. All plans can be canceled at any time with no cancellation fees.

## Support

### How do I get help?

- **Documentation**: Browse this repository for guides and tutorials
- **GitHub Issues**: [Report a bug](https://github.com/1749-io/simba-mmm/issues/new?template=bug_report.yml) or [ask a question](https://github.com/1749-io/simba-mmm/issues/new?template=support_question.yml)
- **Email**: info@1749.io
- **Website**: [getsimba.ai](https://getsimba.ai)

---

*Can't find what you're looking for? [Open a GitHub issue](https://github.com/1749-io/simba-mmm/issues) or email info@1749.io.*
