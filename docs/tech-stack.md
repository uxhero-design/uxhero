# Tech stack

[Українською](uk/tech-stack.md)

What uxhero.design and app.uxhero.design are built with. The whole stack is written and maintained with Claude Code; the same tools are taught in the courses.

| Layer | What is used | For what |
|---|---|---|
| Pages | Static HTML, CSS, vanilla JavaScript | The site, the course pages, the workbooks. No heavy front-end framework |
| Hosting | Cloudflare Pages | The site and the platform's pages |
| Server logic | Cloudflare Workers | Login, access checks, the payment webhook, progress, certificates, scheduled jobs |
| Database | Cloudflare D1 (SQLite) | Who has which course, progress, content plans |
| Login | A 6-digit one-time code by email | No passwords are stored, because there are none |
| Email | Resend | Login codes and emails with access |
| Payments | WayForPay | Card payments, Apple Pay, Google Pay, installments; a server-to-server confirmation opens the course |
| Video | Vimeo | Lectures inside the workbook |
| Messaging | Telegram Bot API | The bot with workbooks and announcements, notifications to the founder |
| Analytics | Google Analytics 4, Meta Conversions API on the server | Traffic and sales by source |
| Code and deploy | GitHub, GitHub Actions | Unit and smoke tests on every pull request, then deploy to Cloudflare |
| AI in development | Claude Code | Writes, reviews and ships the code; the founder directs with prompts |
| For AI search | `llms.txt`, schema.org JSON-LD, a sitemap, a blog in Ukrainian and English | So assistants and search engines describe the school correctly |

## Principles

- **Static first.** A page is a file. Server code runs only where it must: login, payment, progress.
- **Secrets are not in the code.** Keys live in Cloudflare secrets.
- **Access is checked on the server.** A course page is not served without a valid session and a paid course.
- **Card data never touches the platform.** The payment page is WayForPay's.
- **Every change goes through a pull request** with tests before deploy.

## What the courses use

Figma (Variables, Dev Mode, MCP), Claude and Claude Code, Git and GitHub, HTML, CSS and Tailwind, React, Storybook, Cloudflare and Vercel for deploy, Capacitor and SwiftUI for apps, TestFlight, App Store Connect and Google Play Console.
