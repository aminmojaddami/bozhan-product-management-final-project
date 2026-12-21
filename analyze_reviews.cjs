const fs = require('node:fs');
const path = require('node:path');

const REVIEW_FILE = path.join(__dirname, 'assets', 'sources', 'bimebazar-reviews', 'reviews_raw.jsonl');
const DATE = /^[۰-۹0-9]{4}\/[۰-۹0-9]{1,2}\/[۰-۹0-9]{1,2}$/;
const LABELS = new Set(['پیشنهاد میکنم', 'پیشنهاد نمیکنم', 'مطمئن نیستم']);
const THEMES = {
  price: ['قیمت', 'ارزان', 'تخفیف', 'گران', 'نرخ', 'هزینه'],
  claim: ['خسارت', 'غرامت', 'تصادف'],
  support: ['پشتیبان', 'پاسخگو', 'تماس', 'مشاوره', 'پیگیری'],
  trust: ['اعتماد', 'رسمی', 'بیمه مرکزی', 'مجوز', 'شفاف'],
  documents: ['مدرک', 'نامه', 'احراز', 'اصالت', 'کدپستی'],
  speed: ['سریع', 'آنلاین', 'فوری', 'همان روز'],
  installment: ['اقساط', 'قسط', 'اعتباری', 'نقدی', 'پیش پرداخت'],
  renewal: ['تمدید', 'سال بعد', 'دوباره خرید'],
  difficulty: ['گیج', 'نمیدانستم', 'سردرگم', 'پیچیده', 'مقایسه سخت']
};

function normalize(text) {
  return text.replace(/ي/g, 'ی').replace(/ك/g, 'ک').replace(/[\u200c\u200d]/g, '').replace(/\s+/g, ' ').trim();
}

function analyze(content) {
  const rows = content.trim().split(/\r?\n/).map(JSON.parse);
  const reviews = [];
  for (const row of rows) {
    const lines = row.raw.split(/\r?\n/).map(line => line.trim()).filter(Boolean);
    if (!DATE.test(lines[1] || '')) continue;
    const parts = lines.slice(2);
    const label = LABELS.has(parts[0]) ? parts.shift() : null;
    const insuranceType = /^بیمه\s/.test(parts[parts.length - 1] || '') ? parts.pop() : null;
    reviews.push({ company: row.company, date: lines[1], label, insuranceType, text: normalize(parts.join(' ')) });
  }
  const companies = {};
  const labels = {};
  const types = {};
  const themes = Object.fromEntries(Object.keys(THEMES).map(theme => [theme, 0]));
  for (const review of reviews) {
    companies[review.company] = (companies[review.company] || 0) + 1;
    labels[review.label || 'بدون برچسب'] = (labels[review.label || 'بدون برچسب'] || 0) + 1;
    types[review.insuranceType || 'ثبت نشده'] = (types[review.insuranceType || 'ثبت نشده'] || 0) + 1;
    for (const [theme, words] of Object.entries(THEMES)) {
      if (words.some(word => review.text.includes(normalize(word)))) themes[theme]++;
    }
  }
  return { rawRows: rows.length, pageTextRows: rows.length - reviews.length, reviewRows: reviews.length, companies, labels, types, themes };
}

if (require.main === module) {
  console.log(JSON.stringify(analyze(fs.readFileSync(REVIEW_FILE, 'utf8')), null, 2));
}

module.exports = { analyze };
