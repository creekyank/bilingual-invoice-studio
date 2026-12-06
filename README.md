# Bilingual Invoice & Quote Studio | 自由职业者双语报价与账单工作室

A **100% offline, single-file HTML5/CSS/JS** Quotation, Invoice & Receipt generator built for independent developers, cross-border freelancers, and small studios.

无需注册、无需云端订阅、零外部 CDN 依赖——双击 `index.html` 即可生成专业中英双语报价单、账单与收款收据，并一键导出 PDF。

## Key Features / 核心特性

- **100% Private & Offline**: Zero external scripts, fonts, or trackers. Client pricing stays strictly on your own device (`localStorage` auto-save).
- **Instant EN / 中文 Switch**: Switch interface labels and document headings (`QUOTATION`, `INVOICE`, `RECEIPT`) in one click.
- **Built-in 50% Deposit & Milestone Calculator**: Automatically computes **Upfront Deposit Due Now** and **Balance on Delivery** alongside tax & discount.
- **Multi-Currency Ready**: `USD ($)`, `EUR (€)`, `GBP (£)`, `HKD (HK$)`, `CNY (¥)`.
- **Clean PDF Print Layout**: Dedicated `@media print` CSS hides all buttons and exports crisp, client-ready PDF invoices.
- **JSON Import & Export + Dark Mode**: Back up or reuse recurring client templates cleanly.

## Quick Start / 快速使用

1. Download or clone this repository.
2. Open `index.html` in any modern browser (Chrome / Edge / Safari / Firefox).
3. Edit your studio info, line items, and deposit ratio, then click **Print / Save PDF**.

### Deploy Free Live Demo on GitHub Pages
1. Push this repo to GitHub.
2. Go to **Settings -> Pages -> Source: Deploy from a branch (`main` / `/root`)**.
3. Your live interactive demo URL is ready in ~30 seconds!

## Automated Verification / 自动化测试

```bash
python -m unittest discover -v
```

## Commercial Pack & Custom Automation / 商业定制

- Looking for custom invoice automation, batch PDF generation from CSV/Excel, or branded templates? Feel free to open an issue or reach out.
- License: MIT
