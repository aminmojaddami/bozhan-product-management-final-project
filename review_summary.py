"""Aggregate summary of the locally collected insurer-page comments."""

REVIEW_SUMMARY = '''
<section class="case-section" id="review-summary">
<h2><span class="fa">جمع‌بندی اولیهٔ نظرهای کاربران</span><span class="en">Initial summary of user comments</span></h2>
<p class="fa">این جمع‌بندی بر پایهٔ ۷۱۹ نظر تاریخ‌دار از صفحهٔ ۹ شرکت بیمه در بیمه‌بازار است که در ۲۰۲۶-۱۲-۱۱ گردآوری شدند. تعداد نظرها لزوماً برابر با تعداد افراد نیست.</p>
<p class="en">This summary covers 719 dated comments collected on 11 December 2026 from nine insurer pages on BimehBazaar. The number of comments is not necessarily the number of unique people.</p>
<h3 class="fa">تعداد نظرها به تفکیک شرکت</h3><h3 class="en">Comment rows by insurer</h3>
<div class="evidence-table"><table><thead><tr><th><span class="fa">شرکت</span><span class="en">Insurer</span></th><th><span class="fa">تعداد ردیف نظر</span><span class="en">Comment rows</span></th></tr></thead><tbody>
<tr><td><span class="fa">تجارت نو</span><span class="en">Tejarat No</span></td><td><span class="fa">۲۲۰</span><span class="en">220</span></td></tr>
<tr><td><span class="fa">ایران</span><span class="en">Iran</span></td><td><span class="fa">۱۵۹</span><span class="en">159</span></td></tr>
<tr><td><span class="fa">تعاون</span><span class="en">Taavon</span></td><td><span class="fa">۱۲۷</span><span class="en">127</span></td></tr>
<tr><td><span class="fa">رازی</span><span class="en">Razi</span></td><td><span class="fa">۶۸</span><span class="en">68</span></td></tr>
<tr><td><span class="fa">پارسیان</span><span class="en">Parsian</span></td><td><span class="fa">۵۲</span><span class="en">52</span></td></tr>
<tr><td><span class="fa">البرز</span><span class="en">Alborz</span></td><td><span class="fa">۳۰</span><span class="en">30</span></td></tr>
<tr><td><span class="fa">سینا</span><span class="en">Sina</span></td><td><span class="fa">۲۳</span><span class="en">23</span></td></tr>
<tr><td><span class="fa">آسیا</span><span class="en">Asia</span></td><td><span class="fa">۲۱</span><span class="en">21</span></td></tr>
<tr><td><span class="fa">دانا</span><span class="en">Dana</span></td><td><span class="fa">۱۹</span><span class="en">19</span></td></tr>
<tr><th><span class="fa">جمع</span><span class="en">Total</span></th><th><span class="fa">۷۱۹</span><span class="en">719</span></th></tr>
</tbody></table></div>
<h3 class="fa">موضوع‌های پرتکرار در متن نظرها</h3><h3 class="en">Topics mentioned in comment text</h3>
<div class="evidence-table"><table><thead><tr><th><span class="fa">موضوع و نمونهٔ کلیدواژه</span><span class="en">Topic and example keywords</span></th><th><span class="fa">تعداد نظر</span><span class="en">Comments</span></th></tr></thead><tbody>
<tr><td><span class="fa">قیمت: قیمت، ارزان، تخفیف، گران، نرخ، هزینه</span><span class="en">Price: price, cheap, discount, expensive, rate, cost</span></td><td><span class="fa">۱۷۴</span><span class="en">174</span></td></tr>
<tr><td><span class="fa">خسارت: خسارت، غرامت، تصادف</span><span class="en">Claims: claim, compensation, accident</span></td><td><span class="fa">۱۱۳</span><span class="en">113</span></td></tr>
<tr><td><span class="fa">پشتیبانی: پشتیبان، پاسخگو، تماس، مشاوره، پیگیری</span><span class="en">Support: support, response, contact, advice, follow-up</span></td><td><span class="fa">۶۰</span><span class="en">60</span></td></tr>
<tr><td><span class="fa">مدارک و اصالت: مدرک، نامه، احراز، اصالت، کدپستی</span><span class="en">Documents: document, letter, verification, authenticity, postal code</span></td><td><span class="fa">۴۹</span><span class="en">49</span></td></tr>
<tr><td><span class="fa">پرداخت: اقساط، قسط، اعتباری، نقدی، پیش‌پرداخت</span><span class="en">Payment: installments, credit, cash, down payment</span></td><td><span class="fa">۳۰</span><span class="en">30</span></td></tr>
</tbody></table></div>
<p class="fa">این شمارش با جست‌وجوی کلیدواژه در متن نظر انجام شده است. هر نظر می‌تواند در چند موضوع قرار بگیرد؛ اشاره به یک واژه لزوماً نشانهٔ نارضایتی یا اهمیت آن موضوع برای همهٔ خریداران نیست.</p>
<p class="en">Counts come from keyword matches in comment text. A comment can appear in several topics; mentioning a word does not necessarily indicate dissatisfaction or its importance to all buyers.</p>
<p class="fa">در فایل، ۶۶۷ ردیف برچسب «پیشنهاد می‌کنم»، ۱۴ ردیف «پیشنهاد نمی‌کنم» و ۳۸ ردیف «مطمئن نیستم» دارند. این برچسب‌ها نظر ثبت‌شده‌اند، نه ارزیابی مستقل کیفیت شرکت‌ها. از ۷۱۹ ردیف، ۶۲۶ مورد برچسب شخص ثالث، ۱۶ مورد شخص ثالث موتور و ۷۰ مورد بیمه بدنه دارند؛ ۲ مورد تکمیلی و ۵ مورد بدون برچسب رشته‌اند.</p>
<p class="en">The file contains 667 “recommend”, 14 “do not recommend” and 38 “not sure” labels. These are recorded opinions, not independent assessments of insurer quality. Of the 719 rows, 626 are labelled motor third-party, 16 motorcycle third-party, 70 car body, two supplemental health and five have no product label.</p>
<p class="fa">این نظرها نمونه‌ای خودانتخاب‌شده‌اند و تجربهٔ همهٔ خریداران یا علت رهاکردن خرید را نشان نمی‌دهند.</p>
<p class="en">These self-selected comments do not represent all buyers or explain abandoned purchases.</p>
</section>'''
