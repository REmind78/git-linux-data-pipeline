# Git Linux Data Pipeline

## 📌 معرفی پروژه

این پروژه یک ابزار کوچک پردازش لاگ است که فایل رخدادهای یک سرویس (`data/events.csv`) را می‌خواند، داده‌ها را اعتبارسنجی می‌کند، ردیف‌های ناقص یا نامعتبر را نادیده می‌گیرد و یک گزارش خلاصه روزانه (`output/daily_summary.csv`) تولید می‌کند.

هدف این تمرین، پیاده‌سازی عملی گردش کار توسعه و عملیات (DevOps) با استفاده از Linux، Git، GitHub و Docker است — نه ساخت یک سامانه پیچیده.

## 🧰 پیش‌نیازها و نسخه ابزارها

| ابزار | نسخه |
|---|---|
| Ubuntu | (نسخه سیستم شما — از `lsb_release -a` یا `cat /etc/os-release`) |
| Python | 3.14.4 |
| Git | 2.53.0 |
| Docker | 29.1.3 |

## 📁 ساختار پوشه‌ها
git-linux-data-pipeline/
├── data/
│ └── events.csv # داده ورودی نمونه (حداقل ۲۰ ردیف)
├── src/
│ └── process_logs.py # اسکریپت پردازش لاگ
├── output/
│ └── daily_summary.csv # خروجی خلاصه روزانه
├── docs/
│ └── workflow.md # مستندات گردش کار Linux/Git/Docker
├── Dockerfile
├── .gitignore
└── README.md

## 🐍 ساخت و فعال‌سازی محیط Python

```bash
python3 -m venv .venv
source .venv/bin/activate
