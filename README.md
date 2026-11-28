<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/branding/header-mobile-dark.svg">
  <source media="(max-width: 600px)" srcset="assets/branding/header-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/branding/header-dark.svg">
  <img src="assets/branding/header-light.svg" alt="Mehraein Dashtian — Full-Stack Software Developer. Financial workflows, from interface to reliable data." width="1080">
</picture>

[Portfolio](https://ravenumm.github.io/Ravenumm/) · [Résumé](https://ravenumm.github.io/Ravenumm/downloads/Mehraein-Dashtian-Resume.pdf) · [LinkedIn](https://www.linkedin.com/in/mehraein-dashtian) · [Case studies](https://ravenumm.github.io/Ravenumm/#work)

# Engineering, with domain context.

Full-stack software developer and computer engineering student with hands-on experience independently designing, developing, and deploying production financial and gold trading systems. Experienced in web application architecture, database design, transaction management, concurrency control, accounting integrations, and performance optimization using React, Next.js, TypeScript, and PostgreSQL. Combines end-to-end software development capabilities with practical knowledge of gold industry operations and business workflows.

## Engineering profile

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/cards/capabilities-mobile-dark.svg">
  <source media="(max-width: 600px)" srcset="assets/cards/capabilities-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/cards/capabilities-dark.svg">
  <img src="assets/cards/capabilities-light.svg" alt="Full-stack development, financial systems, product engineering and database reliability. Full-stack delivery is the primary practice; the other areas support it." width="1080">
</picture>

**Full-stack development** connects role-specific interfaces with shared authentication and data access. Financial approvals need explicit transaction boundaries; external accounting calls need trackable asynchronous work.

## Technical expertise

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/cards/technologies-mobile-dark.svg">
  <source media="(max-width: 600px)" srcset="assets/cards/technologies-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/cards/technologies-dark.svg">
  <img src="assets/cards/technologies-light.svg" alt="Technology cards: Frontend, Backend, Database, Infrastructure, Testing and quality, and Development tools. Technical context and technology names are also available in real text below." width="1080">
</picture>

React and Next.js with TypeScript/JavaScript support the interfaces; SCSS and Redux Toolkit support styling and state. Node.js REST APIs use Zod, while PostgreSQL and Drizzle ORM handle relational data. Docker Compose defines services, Git and Turborepo organize development, and Node.js Test Runner plus Playwright support checks. I also build Persian and right-to-left interfaces.

## Selected work

Both commercial systems below were independently designed, developed and deployed to production, and are used in real business operations. Source repositories remain private; the diagrams are conceptual.

### Mehraein Gold

A commercial gold and jewelry trading platform, independently designed, developed and deployed to production. Used in real business operations, with customer, administrator and seller applications, wallets and product management.

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/projects/mehraein-gold-mobile-dark.svg">
  <source media="(max-width: 600px)" srcset="assets/projects/mehraein-gold-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/mehraein-gold-dark.svg">
  <img src="assets/projects/mehraein-gold-light.svg" alt="Conceptual Mehraein Gold architecture: customer, administrator and seller applications; shared authentication and database modules; PostgreSQL, a price-monitoring service and Docker Compose." width="1080">
</picture>

**Challenge:** customer, administrator and seller workflows share trading, wallet and product data while needing distinct interfaces.

**Approach:** shared authentication and data modules keep the role-specific applications aligned. A dedicated service handles price monitoring, while Docker Compose defines the multi-service deployment.

[Read the Mehraein Gold case study](https://ravenumm.github.io/Ravenumm/#case-mehraein-gold)

### Hamresid Financial

An operational financial system, independently designed, developed and deployed to production. Used for real deposit, withdrawal, receipt approval and accounting workflows, with a focus on data consistency and traceability.

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/projects/hamresid-mobile-dark.svg">
  <source media="(max-width: 600px)" srcset="assets/projects/hamresid-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/hamresid-dark.svg">
  <img src="assets/projects/hamresid-light.svg" alt="Conceptual Hamresid Financial workflow: receipt submission, validation and database locking, PostgreSQL commit, persistent accounting jobs and external accounting delivery." width="1080">
</picture>

**Challenge:** concurrent receipt approvals and interruptions to external accounting delivery can leave financial state difficult to track.

**Approach:** PostgreSQL transactions and locking support approval consistency; persistent jobs let accounting delivery be tracked separately from the interactive workflow. Receipt processing and progressive transaction loading support the administrative experience.

[Read the Hamresid Financial case study](https://ravenumm.github.io/Ravenumm/#case-hamresid-financial)

## Engineering evidence

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/diagrams/handler-latency-mobile-dark.svg">
  <source media="(max-width: 600px)" srcset="assets/diagrams/handler-latency-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/diagrams/handler-latency-dark.svg">
  <img src="assets/diagrams/handler-latency-light.svg" alt="Recorded server-handler observations: two earlier requests of 6.47 seconds and 8.54 seconds, and one later request of 141 milliseconds. Not a controlled benchmark." width="1080">
</picture>

The documented change moved an external accounting balance inquiry out of the initial dashboard response path. Recorded handler times were **6.47 s** and **8.54 s** for two earlier requests, and **141 ms** for one later request.

These limited observations are not end-to-end browser timings or a controlled load benchmark; they establish no general speedup, throughput or service guarantee. [Measurement context](docs/PROFILE_EVIDENCE.md)

## Connect

I am a computer engineering bachelor’s student and independently designed, developed and deployed two commercial production systems for gold trading and financial operations. Both are used in real business operations. I am interested in teams and businesses that value product quality and thoughtful problem solving.

[Connect with Mehraein Dashtian on LinkedIn](https://www.linkedin.com/in/mehraein-dashtian) · [Profile source](https://github.com/Ravenumm/Ravenumm) · [Icon credits](assets/icons/README.md)

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/branding/footer-mobile-dark.svg">
  <source media="(max-width: 600px)" srcset="assets/branding/footer-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/branding/footer-dark.svg">
  <img src="assets/branding/footer-light.svg" alt="Ravenumm — domain, system, detail." width="1080">
</picture>
