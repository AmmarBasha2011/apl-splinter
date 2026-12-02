# مكتبة splinter للغة APL

اختبار تطبيقات الويب. كلمات عربية للغة APL تلف حزمة Python الحقيقية `splinter`.

## التثبيت

```
عمار مكتبة تحميل splinter
```

أو من داخل مشروعك:

```apl
استورد splinter
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `splinter`، فلازم تكون متسطبة:

```
pip install splinter
```

## الكلمات اللي بتضيفها

**150 عنصراً عربياً** (الدوال: 150، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سبلنتر_إعداد_إعداد` | `splinter.config.Config` | دالة |
| `سبلنتر_بروسير_بروسير` | `splinter.browser.Browser` | دالة |
| `سبلنتر_بروسير_جلب_دريفير` | `splinter.browser.get_driver` | دالة |
| `سبلنتر_دريفير_جد_لينكس_جد_لينكس` | `splinter.driver.find_links.FindLinks` | دالة |
| `سبلنتر_دريفير_جد_لينكس_جد_لينكس_جد_حسب_بارتيال_نص` | `splinter.driver.find_links.FindLinks.find_by_partial_text` | دالة |
| `سبلنتر_دريفير_جد_لينكس_جد_لينكس_جد_حسب_بارتيال_هريف` | `splinter.driver.find_links.FindLinks.find_by_partial_href` | دالة |
| `سبلنتر_دريفير_جد_لينكس_جد_لينكس_جد_حسب_نص` | `splinter.driver.find_links.FindLinks.find_by_text` | دالة |
| `سبلنتر_دريفير_جد_لينكس_جد_لينكس_جد_حسب_هريف` | `splinter.driver.find_links.FindLinks.find_by_href` | دالة |
| `سبلنتر_دريفير_دجانجوكلينت_دجانجو_كلينت` | `splinter.driver.djangoclient.DjangoClient` | دالة |
| `سبلنتر_دريفير_دجانجوكلينت_دجانجو_كلينت_سوبميت_بيانات` | `splinter.driver.djangoclient.DjangoClient.submit_data` | دالة |
| `سبلنتر_دريفير_دجانجوكلينت_كوكي_ماناجير` | `splinter.driver.djangoclient.CookieManager` | دالة |
| `سبلنتر_دريفير_دجانجوكلينت_كوكي_ماناجير_أضف` | `splinter.driver.djangoclient.CookieManager.add` | دالة |
| `سبلنتر_دريفير_دجانجوكلينت_كوكي_ماناجير_احذف` | `splinter.driver.djangoclient.CookieManager.delete` | دالة |
| `سبلنتر_دريفير_دجانجوكلينت_كوكي_ماناجير_احذف_كل` | `splinter.driver.djangoclient.CookieManager.delete_all` | دالة |
| `سبلنتر_دريفير_دجانجوكلينت_كوكي_ماناجير_كل` | `splinter.driver.djangoclient.CookieManager.all` | دالة |
| `سبلنتر_دريفير_دريفير_API` | `splinter.driver.DriverAPI` | دالة |
| `سبلنتر_دريفير_دريفير_API_باك` | `splinter.driver.DriverAPI.back` | دالة |
| `سبلنتر_دريفير_دريفير_API_تشوس` | `splinter.driver.DriverAPI.choose` | دالة |
| `سبلنتر_دريفير_دريفير_API_تشيك` | `splinter.driver.DriverAPI.check` | دالة |
| `سبلنتر_دريفير_دريفير_API_جد_حسب_اسم` | `splinter.driver.DriverAPI.find_by_name` | دالة |
| `سبلنتر_دريفير_دريفير_API_جد_حسب_تاج` | `splinter.driver.DriverAPI.find_by_tag` | دالة |
| `سبلنتر_دريفير_دريفير_API_جد_حسب_قيمة` | `splinter.driver.DriverAPI.find_by_value` | دالة |
| `سبلنتر_دريفير_دريفير_API_جد_حسب_كس` | `splinter.driver.DriverAPI.find_by_css` | دالة |
| `سبلنتر_دريفير_دريفير_API_جد_حسب_كسباث` | `splinter.driver.DriverAPI.find_by_xpath` | دالة |
| `سبلنتر_دريفير_دريفير_API_جد_حسب_نص` | `splinter.driver.DriverAPI.find_by_text` | دالة |
| `سبلنتر_دريفير_دريفير_API_جد_حسب_يد` | `splinter.driver.DriverAPI.find_by_id` | دالة |
| `سبلنتر_دريفير_دريفير_API_جد_خيار_حسب_قيمة` | `splinter.driver.DriverAPI.find_option_by_value` | دالة |
| `سبلنتر_دريفير_دريفير_API_جد_خيار_حسب_نص` | `splinter.driver.DriverAPI.find_option_by_text` | دالة |
| `سبلنتر_دريفير_دريفير_API_جديد_تاب` | `splinter.driver.DriverAPI.new_tab` | دالة |
| `سبلنتر_دريفير_دريفير_API_جلب_اليرت` | `splinter.driver.DriverAPI.get_alert` | دالة |
| `سبلنتر_دريفير_دريفير_API_جلب_يفرام` | `splinter.driver.DriverAPI.get_iframe` | دالة |
| `سبلنتر_دريفير_دريفير_API_ريلود` | `splinter.driver.DriverAPI.reload` | دالة |
| `سبلنتر_دريفير_دريفير_API_سكرينشوت` | `splinter.driver.DriverAPI.screenshot` | دالة |
| `سبلنتر_دريفير_دريفير_API_سيليكت` | `splinter.driver.DriverAPI.select` | دالة |
| `سبلنتر_دريفير_دريفير_API_فوروارد` | `splinter.driver.DriverAPI.forward` | دالة |
| `سبلنتر_دريفير_دريفير_API_فيسيت` | `splinter.driver.DriverAPI.visit` | دالة |
| `سبلنتر_دريفير_دريفير_API_فيل` | `splinter.driver.DriverAPI.fill` | دالة |
| `سبلنتر_دريفير_دريفير_API_فيل_فورم` | `splinter.driver.DriverAPI.fill_form` | دالة |
| `سبلنتر_دريفير_دريفير_API_كويت` | `splinter.driver.DriverAPI.quit` | دالة |
| `سبلنتر_دريفير_دريفير_API_نوع` | `splinter.driver.DriverAPI.type` | دالة |
| `سبلنتر_دريفير_دريفير_API_هتمل_سنابشوت` | `splinter.driver.DriverAPI.html_snapshot` | دالة |
| `سبلنتر_دريفير_دريفير_API_هل_نص_بريسينت` | `splinter.driver.DriverAPI.is_text_present` | دالة |
| `سبلنتر_دريفير_دريفير_API_هل_يليمينت_بريسينت_حسب_اسم` | `splinter.driver.DriverAPI.is_element_present_by_name` | دالة |
| `سبلنتر_دريفير_دريفير_API_هل_يليمينت_بريسينت_حسب_تاج` | `splinter.driver.DriverAPI.is_element_present_by_tag` | دالة |
| `سبلنتر_دريفير_دريفير_API_هل_يليمينت_بريسينت_حسب_قيمة` | `splinter.driver.DriverAPI.is_element_present_by_value` | دالة |
| `سبلنتر_دريفير_دريفير_API_هل_يليمينت_بريسينت_حسب_كس` | `splinter.driver.DriverAPI.is_element_present_by_css` | دالة |
| `سبلنتر_دريفير_دريفير_API_هل_يليمينت_بريسينت_حسب_كسباث` | `splinter.driver.DriverAPI.is_element_present_by_xpath` | دالة |
| `سبلنتر_دريفير_دريفير_API_هل_يليمينت_بريسينت_حسب_نص` | `splinter.driver.DriverAPI.is_element_present_by_text` | دالة |
| `سبلنتر_دريفير_دريفير_API_هل_يليمينت_بريسينت_حسب_يد` | `splinter.driver.DriverAPI.is_element_present_by_id` | دالة |
| `سبلنتر_دريفير_دريفير_API_هل_يليمينت_نوت_بريسينت_حسب_اسم` | `splinter.driver.DriverAPI.is_element_not_present_by_name` | دالة |
| `سبلنتر_دريفير_دريفير_API_هل_يليمينت_نوت_بريسينت_حسب_تاج` | `splinter.driver.DriverAPI.is_element_not_present_by_tag` | دالة |
| `سبلنتر_دريفير_دريفير_API_هل_يليمينت_نوت_بريسينت_حسب_قيمة` | `splinter.driver.DriverAPI.is_element_not_present_by_value` | دالة |
| `سبلنتر_دريفير_دريفير_API_هل_يليمينت_نوت_بريسينت_حسب_كس` | `splinter.driver.DriverAPI.is_element_not_present_by_css` | دالة |
| `سبلنتر_دريفير_دريفير_API_هل_يليمينت_نوت_بريسينت_حسب_كسباث` | `splinter.driver.DriverAPI.is_element_not_present_by_xpath` | دالة |
| `سبلنتر_دريفير_دريفير_API_هل_يليمينت_نوت_بريسينت_حسب_نص` | `splinter.driver.DriverAPI.is_element_not_present_by_text` | دالة |
| `سبلنتر_دريفير_دريفير_API_هل_يليمينت_نوت_بريسينت_حسب_يد` | `splinter.driver.DriverAPI.is_element_not_present_by_id` | دالة |
| `سبلنتر_دريفير_دريفير_API_ونتشيك` | `splinter.driver.DriverAPI.uncheck` | دالة |
| `سبلنتر_دريفير_دريفير_API_يفالوات_سكريبت` | `splinter.driver.DriverAPI.evaluate_script` | دالة |
| `سبلنتر_دريفير_دريفير_API_يكسيكوت_سكريبت` | `splinter.driver.DriverAPI.execute_script` | دالة |
| `سبلنتر_دريفير_فلاسكلينت_فلاسك_كلينت` | `splinter.driver.flaskclient.FlaskClient` | دالة |
| `سبلنتر_دريفير_فلاسكلينت_فلاسك_كلينت_سوبميت_بيانات` | `splinter.driver.flaskclient.FlaskClient.submit_data` | دالة |
| `سبلنتر_دريفير_فلاسكلينت_كوكي_ماناجير` | `splinter.driver.flaskclient.CookieManager` | دالة |
| `سبلنتر_دريفير_فلاسكلينت_كوكي_ماناجير_أضف` | `splinter.driver.flaskclient.CookieManager.add` | دالة |
| `سبلنتر_دريفير_فلاسكلينت_كوكي_ماناجير_احذف` | `splinter.driver.flaskclient.CookieManager.delete` | دالة |
| `سبلنتر_دريفير_فلاسكلينت_كوكي_ماناجير_احذف_كل` | `splinter.driver.flaskclient.CookieManager.delete_all` | دالة |
| `سبلنتر_دريفير_فلاسكلينت_كوكي_ماناجير_كل` | `splinter.driver.flaskclient.CookieManager.all` | دالة |
| `سبلنتر_دريفير_لكسملدريفير_لكسمل_خيار_يليمينت` | `splinter.driver.lxmldriver.LxmlOptionElement` | دالة |
| `سبلنتر_دريفير_لكسملدريفير_لكسمل_دريفير` | `splinter.driver.lxmldriver.LxmlDriver` | دالة |
| `سبلنتر_دريفير_لكسملدريفير_لكسمل_دريفير_اتاتش_ملف` | `splinter.driver.lxmldriver.LxmlDriver.attach_file` | دالة |
| `سبلنتر_دريفير_لكسملدريفير_لكسمل_دريفير_باك` | `splinter.driver.lxmldriver.LxmlDriver.back` | دالة |
| `سبلنتر_دريفير_لكسملدريفير_لكسمل_دريفير_تشوس` | `splinter.driver.lxmldriver.LxmlDriver.choose` | دالة |
| `سبلنتر_دريفير_لكسملدريفير_لكسمل_دريفير_تشيك` | `splinter.driver.lxmldriver.LxmlDriver.check` | دالة |
| `سبلنتر_دريفير_لكسملدريفير_لكسمل_دريفير_جد_حسب_اسم` | `splinter.driver.lxmldriver.LxmlDriver.find_by_name` | دالة |
| `سبلنتر_دريفير_لكسملدريفير_لكسمل_دريفير_جد_حسب_تاج` | `splinter.driver.lxmldriver.LxmlDriver.find_by_tag` | دالة |
| `سبلنتر_دريفير_لكسملدريفير_لكسمل_دريفير_جد_حسب_قيمة` | `splinter.driver.lxmldriver.LxmlDriver.find_by_value` | دالة |
| `سبلنتر_دريفير_لكسملدريفير_لكسمل_دريفير_جد_حسب_كس` | `splinter.driver.lxmldriver.LxmlDriver.find_by_css` | دالة |
| `سبلنتر_دريفير_لكسملدريفير_لكسمل_دريفير_جد_حسب_كسباث` | `splinter.driver.lxmldriver.LxmlDriver.find_by_xpath` | دالة |
| `سبلنتر_دريفير_لكسملدريفير_لكسمل_دريفير_جد_حسب_نص` | `splinter.driver.lxmldriver.LxmlDriver.find_by_text` | دالة |
| `سبلنتر_دريفير_لكسملدريفير_لكسمل_دريفير_جد_حسب_يد` | `splinter.driver.lxmldriver.LxmlDriver.find_by_id` | دالة |
| `سبلنتر_دريفير_لكسملدريفير_لكسمل_دريفير_جد_خيار_حسب_قيمة` | `splinter.driver.lxmldriver.LxmlDriver.find_option_by_value` | دالة |
| `سبلنتر_دريفير_لكسملدريفير_لكسمل_دريفير_جد_خيار_حسب_نص` | `splinter.driver.lxmldriver.LxmlDriver.find_option_by_text` | دالة |
| `سبلنتر_دريفير_لكسملدريفير_لكسمل_دريفير_ريلود` | `splinter.driver.lxmldriver.LxmlDriver.reload` | دالة |
| `سبلنتر_دريفير_لكسملدريفير_لكسمل_دريفير_سوبميت` | `splinter.driver.lxmldriver.LxmlDriver.submit` | دالة |
| `سبلنتر_دريفير_لكسملدريفير_لكسمل_دريفير_سوبميت_بيانات` | `splinter.driver.lxmldriver.LxmlDriver.submit_data` | دالة |
| `سبلنتر_دريفير_لكسملدريفير_لكسمل_دريفير_سيرياليز` | `splinter.driver.lxmldriver.LxmlDriver.serialize` | دالة |
| `سبلنتر_دريفير_لكسملدريفير_لكسمل_دريفير_سيليكت` | `splinter.driver.lxmldriver.LxmlDriver.select` | دالة |
| `سبلنتر_دريفير_لكسملدريفير_لكسمل_دريفير_فوروارد` | `splinter.driver.lxmldriver.LxmlDriver.forward` | دالة |
| `سبلنتر_دريفير_لكسملدريفير_لكسمل_دريفير_فيسيت` | `splinter.driver.lxmldriver.LxmlDriver.visit` | دالة |
| `سبلنتر_دريفير_لكسملدريفير_لكسمل_دريفير_فيل` | `splinter.driver.lxmldriver.LxmlDriver.fill` | دالة |
| `سبلنتر_دريفير_لكسملدريفير_لكسمل_دريفير_فيل_فورم` | `splinter.driver.lxmldriver.LxmlDriver.fill_form` | دالة |
| `سبلنتر_دريفير_لكسملدريفير_لكسمل_دريفير_كويت` | `splinter.driver.lxmldriver.LxmlDriver.quit` | دالة |
| `سبلنتر_دريفير_لكسملدريفير_لكسمل_دريفير_هل_نص_بريسينت` | `splinter.driver.lxmldriver.LxmlDriver.is_text_present` | دالة |
| `سبلنتر_دريفير_لكسملدريفير_لكسمل_دريفير_هل_نص_نوت_بريسينت` | `splinter.driver.lxmldriver.LxmlDriver.is_text_not_present` | دالة |
| `سبلنتر_دريفير_لكسملدريفير_لكسمل_دريفير_ونتشيك` | `splinter.driver.lxmldriver.LxmlDriver.uncheck` | دالة |
| `سبلنتر_دريفير_لكسملدريفير_لكسمل_كونترول_يليمينت` | `splinter.driver.lxmldriver.LxmlControlElement` | دالة |
| `سبلنتر_دريفير_لكسملدريفير_لكسمل_كونترول_يليمينت_سيليكت` | `splinter.driver.lxmldriver.LxmlControlElement.select` | دالة |
| `سبلنتر_دريفير_لكسملدريفير_لكسمل_كونترول_يليمينت_فيل` | `splinter.driver.lxmldriver.LxmlControlElement.fill` | دالة |
| `سبلنتر_دريفير_لكسملدريفير_لكسمل_كونترول_يليمينت_كليك` | `splinter.driver.lxmldriver.LxmlControlElement.click` | دالة |
| `سبلنتر_دريفير_لكسملدريفير_لكسمل_لينك_يليمينت` | `splinter.driver.lxmldriver.LxmlLinkElement` | دالة |
| `سبلنتر_دريفير_لكسملدريفير_لكسمل_لينك_يليمينت_كليك` | `splinter.driver.lxmldriver.LxmlLinkElement.click` | دالة |
| `سبلنتر_دريفير_لكسملدريفير_لكسمل_يليمينت` | `splinter.driver.lxmldriver.LxmlElement` | دالة |
| `سبلنتر_دريفير_لكسملدريفير_لكسمل_يليمينت_جد_حسب_اسم` | `splinter.driver.lxmldriver.LxmlElement.find_by_name` | دالة |
| `سبلنتر_دريفير_لكسملدريفير_لكسمل_يليمينت_جد_حسب_تاج` | `splinter.driver.lxmldriver.LxmlElement.find_by_tag` | دالة |
| `سبلنتر_دريفير_لكسملدريفير_لكسمل_يليمينت_جد_حسب_قيمة` | `splinter.driver.lxmldriver.LxmlElement.find_by_value` | دالة |
| `سبلنتر_دريفير_لكسملدريفير_لكسمل_يليمينت_جد_حسب_كس` | `splinter.driver.lxmldriver.LxmlElement.find_by_css` | دالة |
| `سبلنتر_دريفير_لكسملدريفير_لكسمل_يليمينت_جد_حسب_كسباث` | `splinter.driver.lxmldriver.LxmlElement.find_by_xpath` | دالة |
| `سبلنتر_دريفير_لكسملدريفير_لكسمل_يليمينت_جد_حسب_نص` | `splinter.driver.lxmldriver.LxmlElement.find_by_text` | دالة |
| `سبلنتر_دريفير_لكسملدريفير_لكسمل_يليمينت_جد_حسب_يد` | `splinter.driver.lxmldriver.LxmlElement.find_by_id` | دالة |
| `سبلنتر_دريفير_لكسملدريفير_لكسمل_يليمينت_يملك_كلاس` | `splinter.driver.lxmldriver.LxmlElement.has_class` | دالة |
| `سبلنتر_دريفير_يليمينت_API` | `splinter.driver.ElementAPI` | دالة |
| `سبلنتر_دريفير_يليمينت_API_امسح` | `splinter.driver.ElementAPI.clear` | دالة |
| `سبلنتر_دريفير_يليمينت_API_تشيك` | `splinter.driver.ElementAPI.check` | دالة |
| `سبلنتر_دريفير_يليمينت_API_سكرينشوت` | `splinter.driver.ElementAPI.screenshot` | دالة |
| `سبلنتر_دريفير_يليمينت_API_سيليكت` | `splinter.driver.ElementAPI.select` | دالة |
| `سبلنتر_دريفير_يليمينت_API_فيل` | `splinter.driver.ElementAPI.fill` | دالة |
| `سبلنتر_دريفير_يليمينت_API_كليك` | `splinter.driver.ElementAPI.click` | دالة |
| `سبلنتر_دريفير_يليمينت_API_ماوس_اوت` | `splinter.driver.ElementAPI.mouse_out` | دالة |
| `سبلنتر_دريفير_يليمينت_API_ماوس_وفير` | `splinter.driver.ElementAPI.mouse_over` | دالة |
| `سبلنتر_دريفير_يليمينت_API_نوع` | `splinter.driver.ElementAPI.type` | دالة |
| `سبلنتر_دريفير_يليمينت_API_هل_فيسيبل` | `splinter.driver.ElementAPI.is_visible` | دالة |
| `سبلنتر_دريفير_يليمينت_API_هل_نوت_فيسيبل` | `splinter.driver.ElementAPI.is_not_visible` | دالة |
| `سبلنتر_دريفير_يليمينت_API_ونتشيك` | `splinter.driver.ElementAPI.uncheck` | دالة |
| `سبلنتر_دريفير_يليمينت_API_يملك_كلاس` | `splinter.driver.ElementAPI.has_class` | دالة |
| `سبلنتر_دريفير_يليمينت_بريسينت_يليمينت_بريسينت_ميكس_ين` | `splinter.driver.element_present.ElementPresentMixIn` | دالة |
| `سبلنتر_دريفير_يليمينت_بريسينت_يليمينت_بريسينت_ميكس_ين_هل_يليمينت_بريسينت_حسب_اسم` | `splinter.driver.element_present.ElementPresentMixIn.is_element_present_by_name` | دالة |
| `سبلنتر_دريفير_يليمينت_بريسينت_يليمينت_بريسينت_ميكس_ين_هل_يليمينت_بريسينت_حسب_تاج` | `splinter.driver.element_present.ElementPresentMixIn.is_element_present_by_tag` | دالة |
| `سبلنتر_دريفير_يليمينت_بريسينت_يليمينت_بريسينت_ميكس_ين_هل_يليمينت_بريسينت_حسب_قيمة` | `splinter.driver.element_present.ElementPresentMixIn.is_element_present_by_value` | دالة |
| `سبلنتر_دريفير_يليمينت_بريسينت_يليمينت_بريسينت_ميكس_ين_هل_يليمينت_بريسينت_حسب_كس` | `splinter.driver.element_present.ElementPresentMixIn.is_element_present_by_css` | دالة |
| `سبلنتر_دريفير_يليمينت_بريسينت_يليمينت_بريسينت_ميكس_ين_هل_يليمينت_بريسينت_حسب_كسباث` | `splinter.driver.element_present.ElementPresentMixIn.is_element_present_by_xpath` | دالة |
| `سبلنتر_دريفير_يليمينت_بريسينت_يليمينت_بريسينت_ميكس_ين_هل_يليمينت_بريسينت_حسب_نص` | `splinter.driver.element_present.ElementPresentMixIn.is_element_present_by_text` | دالة |
| `سبلنتر_دريفير_يليمينت_بريسينت_يليمينت_بريسينت_ميكس_ين_هل_يليمينت_بريسينت_حسب_يد` | `splinter.driver.element_present.ElementPresentMixIn.is_element_present_by_id` | دالة |
| `سبلنتر_دريفير_يليمينت_بريسينت_يليمينت_بريسينت_ميكس_ين_هل_يليمينت_نوت_بريسينت_حسب_اسم` | `splinter.driver.element_present.ElementPresentMixIn.is_element_not_present_by_name` | دالة |
| `سبلنتر_دريفير_يليمينت_بريسينت_يليمينت_بريسينت_ميكس_ين_هل_يليمينت_نوت_بريسينت_حسب_تاج` | `splinter.driver.element_present.ElementPresentMixIn.is_element_not_present_by_tag` | دالة |
| `سبلنتر_دريفير_يليمينت_بريسينت_يليمينت_بريسينت_ميكس_ين_هل_يليمينت_نوت_بريسينت_حسب_قيمة` | `splinter.driver.element_present.ElementPresentMixIn.is_element_not_present_by_value` | دالة |
| `سبلنتر_دريفير_يليمينت_بريسينت_يليمينت_بريسينت_ميكس_ين_هل_يليمينت_نوت_بريسينت_حسب_كس` | `splinter.driver.element_present.ElementPresentMixIn.is_element_not_present_by_css` | دالة |
| `سبلنتر_دريفير_يليمينت_بريسينت_يليمينت_بريسينت_ميكس_ين_هل_يليمينت_نوت_بريسينت_حسب_كسباث` | `splinter.driver.element_present.ElementPresentMixIn.is_element_not_present_by_xpath` | دالة |
| `سبلنتر_دريفير_يليمينت_بريسينت_يليمينت_بريسينت_ميكس_ين_هل_يليمينت_نوت_بريسينت_حسب_نص` | `splinter.driver.element_present.ElementPresentMixIn.is_element_not_present_by_text` | دالة |
| `سبلنتر_دريفير_يليمينت_بريسينت_يليمينت_بريسينت_ميكس_ين_هل_يليمينت_نوت_بريسينت_حسب_يد` | `splinter.driver.element_present.ElementPresentMixIn.is_element_not_present_by_id` | دالة |
| `سبلنتر_ريكويست_هاندلير_ستاتوس_كود_ستاتوس_كود` | `splinter.request_handler.status_code.StatusCode` | دالة |
| `سبلنتر_ريكويست_هاندلير_ستاتوس_كود_ستاتوس_كود_هل_سوكسيس` | `splinter.request_handler.status_code.StatusCode.is_success` | دالة |
| `سبلنتر_كوكي_ماناجير_كوكي_ماناجير_API` | `splinter.cookie_manager.CookieManagerAPI` | دالة |
| `سبلنتر_كوكي_ماناجير_كوكي_ماناجير_API_أضف` | `splinter.cookie_manager.CookieManagerAPI.add` | دالة |
| `سبلنتر_كوكي_ماناجير_كوكي_ماناجير_API_احذف` | `splinter.cookie_manager.CookieManagerAPI.delete` | دالة |
| `سبلنتر_كوكي_ماناجير_كوكي_ماناجير_API_احذف_كل` | `splinter.cookie_manager.CookieManagerAPI.delete_all` | دالة |
| `سبلنتر_كوكي_ماناجير_كوكي_ماناجير_API_كل` | `splinter.cookie_manager.CookieManagerAPI.all` | دالة |
| `سبلنتر_ميتا_ينهيريتيد_دوكس` | `splinter.meta.InheritedDocs` | دالة |
| `سبلنتر_يكسيبتيونس_دريفير_نوت_فاوند_خطأ` | `splinter.exceptions.DriverNotFoundError` | دالة |
| `سبلنتر_يكسيبتيونس_يليمينت_دويس_نوت_يكسيست` | `splinter.exceptions.ElementDoesNotExist` | دالة |
| `سبلنتر_يليمينت_قائمة_يليمينت_قائمة` | `splinter.element_list.ElementList` | دالة |
| `سبلنتر_يليمينت_قائمة_يليمينت_قائمة_هل_يمبتي` | `splinter.element_list.ElementList.is_empty` | دالة |
