# 📧 mimo-email-writer

> AI Professional Email Writer powered by MiMo V2.5

[![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)](https://python.org)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![MiMo](https://img.shields.io/badge/Model-MiMo--V2.5-orange.svg)](https://xiaomi.com)

```
┌─────────────────────────────────────────┐
│         📧 Email Writer Engine          │
├─────────────────────────────────────────┤
│  Context + Tone + Recipient             │
│           ↓                             │
│    ┌──────────────┐                     │
│    │  MiMo V2.5   │                     │
│    │   Engine     │                     │
│    └──────┬───────┘                     │
│           ↓                             │
│  Draft Email + Follow-up + Subjects     │
│  + Templates + Sequences                │
└─────────────────────────────────────────┘
```

## 🚀 Quick Start

```bash
pip install -r requirements.txt
python src/app.py
```

Open `http://localhost:5000` in your browser.

## ✨ Features

- 🎨 **Tone Selection** — Professional, Casual, Urgent, Friendly
- 🔄 **Follow-up Generation** — Auto-generate follow-up sequences
- 📝 **Subject Line A/B** — Multiple subject line variants
- 🌍 **Multi-language** — Support for multiple languages
- 📚 **Template Library** — Pre-built email templates
- 📧 **Email Sequence** — Multi-step email sequences

## ⚙️ Configuration

Set your MiMo API key:
```bash
export MIMO_API_KEY="your-api-key"
```

## 📊 Performance

- Average response time: ~2s
- Template loading: <100ms
- Supports 10+ languages

## 📜 License

MIT License — see [LICENSE](LICENSE) for details.
