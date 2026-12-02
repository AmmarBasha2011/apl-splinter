"""مولّد تلقائياً — مكتبة splinter لـ APL.

اختبار تطبيقات الويب.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية splinter، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SPLINTER_FUNCS = {
    "سبلنتر_إعداد_إعداد": "splinter.config.Config",
    "سبلنتر_بروسير_بروسير": "splinter.browser.Browser",
    "سبلنتر_بروسير_جلب_دريفير": "splinter.browser.get_driver",
    "سبلنتر_دريفير_جد_لينكس_جد_لينكس": "splinter.driver.find_links.FindLinks",
    "سبلنتر_دريفير_جد_لينكس_جد_لينكس_جد_حسب_بارتيال_نص": "splinter.driver.find_links.FindLinks.find_by_partial_text",
    "سبلنتر_دريفير_جد_لينكس_جد_لينكس_جد_حسب_بارتيال_هريف": "splinter.driver.find_links.FindLinks.find_by_partial_href",
    "سبلنتر_دريفير_جد_لينكس_جد_لينكس_جد_حسب_نص": "splinter.driver.find_links.FindLinks.find_by_text",
    "سبلنتر_دريفير_جد_لينكس_جد_لينكس_جد_حسب_هريف": "splinter.driver.find_links.FindLinks.find_by_href",
    "سبلنتر_دريفير_دجانجوكلينت_دجانجو_كلينت": "splinter.driver.djangoclient.DjangoClient",
    "سبلنتر_دريفير_دجانجوكلينت_دجانجو_كلينت_سوبميت_بيانات": "splinter.driver.djangoclient.DjangoClient.submit_data",
    "سبلنتر_دريفير_دجانجوكلينت_كوكي_ماناجير": "splinter.driver.djangoclient.CookieManager",
    "سبلنتر_دريفير_دجانجوكلينت_كوكي_ماناجير_أضف": "splinter.driver.djangoclient.CookieManager.add",
    "سبلنتر_دريفير_دجانجوكلينت_كوكي_ماناجير_احذف": "splinter.driver.djangoclient.CookieManager.delete",
    "سبلنتر_دريفير_دجانجوكلينت_كوكي_ماناجير_احذف_كل": "splinter.driver.djangoclient.CookieManager.delete_all",
    "سبلنتر_دريفير_دجانجوكلينت_كوكي_ماناجير_كل": "splinter.driver.djangoclient.CookieManager.all",
    "سبلنتر_دريفير_دريفير_API": "splinter.driver.DriverAPI",
    "سبلنتر_دريفير_دريفير_API_باك": "splinter.driver.DriverAPI.back",
    "سبلنتر_دريفير_دريفير_API_تشوس": "splinter.driver.DriverAPI.choose",
    "سبلنتر_دريفير_دريفير_API_تشيك": "splinter.driver.DriverAPI.check",
    "سبلنتر_دريفير_دريفير_API_جد_حسب_اسم": "splinter.driver.DriverAPI.find_by_name",
    "سبلنتر_دريفير_دريفير_API_جد_حسب_تاج": "splinter.driver.DriverAPI.find_by_tag",
    "سبلنتر_دريفير_دريفير_API_جد_حسب_قيمة": "splinter.driver.DriverAPI.find_by_value",
    "سبلنتر_دريفير_دريفير_API_جد_حسب_كس": "splinter.driver.DriverAPI.find_by_css",
    "سبلنتر_دريفير_دريفير_API_جد_حسب_كسباث": "splinter.driver.DriverAPI.find_by_xpath",
    "سبلنتر_دريفير_دريفير_API_جد_حسب_نص": "splinter.driver.DriverAPI.find_by_text",
    "سبلنتر_دريفير_دريفير_API_جد_حسب_يد": "splinter.driver.DriverAPI.find_by_id",
    "سبلنتر_دريفير_دريفير_API_جد_خيار_حسب_قيمة": "splinter.driver.DriverAPI.find_option_by_value",
    "سبلنتر_دريفير_دريفير_API_جد_خيار_حسب_نص": "splinter.driver.DriverAPI.find_option_by_text",
    "سبلنتر_دريفير_دريفير_API_جديد_تاب": "splinter.driver.DriverAPI.new_tab",
    "سبلنتر_دريفير_دريفير_API_جلب_اليرت": "splinter.driver.DriverAPI.get_alert",
    "سبلنتر_دريفير_دريفير_API_جلب_يفرام": "splinter.driver.DriverAPI.get_iframe",
    "سبلنتر_دريفير_دريفير_API_ريلود": "splinter.driver.DriverAPI.reload",
    "سبلنتر_دريفير_دريفير_API_سكرينشوت": "splinter.driver.DriverAPI.screenshot",
    "سبلنتر_دريفير_دريفير_API_سيليكت": "splinter.driver.DriverAPI.select",
    "سبلنتر_دريفير_دريفير_API_فوروارد": "splinter.driver.DriverAPI.forward",
    "سبلنتر_دريفير_دريفير_API_فيسيت": "splinter.driver.DriverAPI.visit",
    "سبلنتر_دريفير_دريفير_API_فيل": "splinter.driver.DriverAPI.fill",
    "سبلنتر_دريفير_دريفير_API_فيل_فورم": "splinter.driver.DriverAPI.fill_form",
    "سبلنتر_دريفير_دريفير_API_كويت": "splinter.driver.DriverAPI.quit",
    "سبلنتر_دريفير_دريفير_API_نوع": "splinter.driver.DriverAPI.type",
    "سبلنتر_دريفير_دريفير_API_هتمل_سنابشوت": "splinter.driver.DriverAPI.html_snapshot",
    "سبلنتر_دريفير_دريفير_API_هل_نص_بريسينت": "splinter.driver.DriverAPI.is_text_present",
    "سبلنتر_دريفير_دريفير_API_هل_يليمينت_بريسينت_حسب_اسم": "splinter.driver.DriverAPI.is_element_present_by_name",
    "سبلنتر_دريفير_دريفير_API_هل_يليمينت_بريسينت_حسب_تاج": "splinter.driver.DriverAPI.is_element_present_by_tag",
    "سبلنتر_دريفير_دريفير_API_هل_يليمينت_بريسينت_حسب_قيمة": "splinter.driver.DriverAPI.is_element_present_by_value",
    "سبلنتر_دريفير_دريفير_API_هل_يليمينت_بريسينت_حسب_كس": "splinter.driver.DriverAPI.is_element_present_by_css",
    "سبلنتر_دريفير_دريفير_API_هل_يليمينت_بريسينت_حسب_كسباث": "splinter.driver.DriverAPI.is_element_present_by_xpath",
    "سبلنتر_دريفير_دريفير_API_هل_يليمينت_بريسينت_حسب_نص": "splinter.driver.DriverAPI.is_element_present_by_text",
    "سبلنتر_دريفير_دريفير_API_هل_يليمينت_بريسينت_حسب_يد": "splinter.driver.DriverAPI.is_element_present_by_id",
    "سبلنتر_دريفير_دريفير_API_هل_يليمينت_نوت_بريسينت_حسب_اسم": "splinter.driver.DriverAPI.is_element_not_present_by_name",
    "سبلنتر_دريفير_دريفير_API_هل_يليمينت_نوت_بريسينت_حسب_تاج": "splinter.driver.DriverAPI.is_element_not_present_by_tag",
    "سبلنتر_دريفير_دريفير_API_هل_يليمينت_نوت_بريسينت_حسب_قيمة": "splinter.driver.DriverAPI.is_element_not_present_by_value",
    "سبلنتر_دريفير_دريفير_API_هل_يليمينت_نوت_بريسينت_حسب_كس": "splinter.driver.DriverAPI.is_element_not_present_by_css",
    "سبلنتر_دريفير_دريفير_API_هل_يليمينت_نوت_بريسينت_حسب_كسباث": "splinter.driver.DriverAPI.is_element_not_present_by_xpath",
    "سبلنتر_دريفير_دريفير_API_هل_يليمينت_نوت_بريسينت_حسب_نص": "splinter.driver.DriverAPI.is_element_not_present_by_text",
    "سبلنتر_دريفير_دريفير_API_هل_يليمينت_نوت_بريسينت_حسب_يد": "splinter.driver.DriverAPI.is_element_not_present_by_id",
    "سبلنتر_دريفير_دريفير_API_ونتشيك": "splinter.driver.DriverAPI.uncheck",
    "سبلنتر_دريفير_دريفير_API_يفالوات_سكريبت": "splinter.driver.DriverAPI.evaluate_script",
    "سبلنتر_دريفير_دريفير_API_يكسيكوت_سكريبت": "splinter.driver.DriverAPI.execute_script",
    "سبلنتر_دريفير_فلاسكلينت_فلاسك_كلينت": "splinter.driver.flaskclient.FlaskClient",
    "سبلنتر_دريفير_فلاسكلينت_فلاسك_كلينت_سوبميت_بيانات": "splinter.driver.flaskclient.FlaskClient.submit_data",
    "سبلنتر_دريفير_فلاسكلينت_كوكي_ماناجير": "splinter.driver.flaskclient.CookieManager",
    "سبلنتر_دريفير_فلاسكلينت_كوكي_ماناجير_أضف": "splinter.driver.flaskclient.CookieManager.add",
    "سبلنتر_دريفير_فلاسكلينت_كوكي_ماناجير_احذف": "splinter.driver.flaskclient.CookieManager.delete",
    "سبلنتر_دريفير_فلاسكلينت_كوكي_ماناجير_احذف_كل": "splinter.driver.flaskclient.CookieManager.delete_all",
    "سبلنتر_دريفير_فلاسكلينت_كوكي_ماناجير_كل": "splinter.driver.flaskclient.CookieManager.all",
    "سبلنتر_دريفير_لكسملدريفير_لكسمل_خيار_يليمينت": "splinter.driver.lxmldriver.LxmlOptionElement",
    "سبلنتر_دريفير_لكسملدريفير_لكسمل_دريفير": "splinter.driver.lxmldriver.LxmlDriver",
    "سبلنتر_دريفير_لكسملدريفير_لكسمل_دريفير_اتاتش_ملف": "splinter.driver.lxmldriver.LxmlDriver.attach_file",
    "سبلنتر_دريفير_لكسملدريفير_لكسمل_دريفير_باك": "splinter.driver.lxmldriver.LxmlDriver.back",
    "سبلنتر_دريفير_لكسملدريفير_لكسمل_دريفير_تشوس": "splinter.driver.lxmldriver.LxmlDriver.choose",
    "سبلنتر_دريفير_لكسملدريفير_لكسمل_دريفير_تشيك": "splinter.driver.lxmldriver.LxmlDriver.check",
    "سبلنتر_دريفير_لكسملدريفير_لكسمل_دريفير_جد_حسب_اسم": "splinter.driver.lxmldriver.LxmlDriver.find_by_name",
    "سبلنتر_دريفير_لكسملدريفير_لكسمل_دريفير_جد_حسب_تاج": "splinter.driver.lxmldriver.LxmlDriver.find_by_tag",
    "سبلنتر_دريفير_لكسملدريفير_لكسمل_دريفير_جد_حسب_قيمة": "splinter.driver.lxmldriver.LxmlDriver.find_by_value",
    "سبلنتر_دريفير_لكسملدريفير_لكسمل_دريفير_جد_حسب_كس": "splinter.driver.lxmldriver.LxmlDriver.find_by_css",
    "سبلنتر_دريفير_لكسملدريفير_لكسمل_دريفير_جد_حسب_كسباث": "splinter.driver.lxmldriver.LxmlDriver.find_by_xpath",
    "سبلنتر_دريفير_لكسملدريفير_لكسمل_دريفير_جد_حسب_نص": "splinter.driver.lxmldriver.LxmlDriver.find_by_text",
    "سبلنتر_دريفير_لكسملدريفير_لكسمل_دريفير_جد_حسب_يد": "splinter.driver.lxmldriver.LxmlDriver.find_by_id",
    "سبلنتر_دريفير_لكسملدريفير_لكسمل_دريفير_جد_خيار_حسب_قيمة": "splinter.driver.lxmldriver.LxmlDriver.find_option_by_value",
    "سبلنتر_دريفير_لكسملدريفير_لكسمل_دريفير_جد_خيار_حسب_نص": "splinter.driver.lxmldriver.LxmlDriver.find_option_by_text",
    "سبلنتر_دريفير_لكسملدريفير_لكسمل_دريفير_ريلود": "splinter.driver.lxmldriver.LxmlDriver.reload",
    "سبلنتر_دريفير_لكسملدريفير_لكسمل_دريفير_سوبميت": "splinter.driver.lxmldriver.LxmlDriver.submit",
    "سبلنتر_دريفير_لكسملدريفير_لكسمل_دريفير_سوبميت_بيانات": "splinter.driver.lxmldriver.LxmlDriver.submit_data",
    "سبلنتر_دريفير_لكسملدريفير_لكسمل_دريفير_سيرياليز": "splinter.driver.lxmldriver.LxmlDriver.serialize",
    "سبلنتر_دريفير_لكسملدريفير_لكسمل_دريفير_سيليكت": "splinter.driver.lxmldriver.LxmlDriver.select",
    "سبلنتر_دريفير_لكسملدريفير_لكسمل_دريفير_فوروارد": "splinter.driver.lxmldriver.LxmlDriver.forward",
    "سبلنتر_دريفير_لكسملدريفير_لكسمل_دريفير_فيسيت": "splinter.driver.lxmldriver.LxmlDriver.visit",
    "سبلنتر_دريفير_لكسملدريفير_لكسمل_دريفير_فيل": "splinter.driver.lxmldriver.LxmlDriver.fill",
    "سبلنتر_دريفير_لكسملدريفير_لكسمل_دريفير_فيل_فورم": "splinter.driver.lxmldriver.LxmlDriver.fill_form",
    "سبلنتر_دريفير_لكسملدريفير_لكسمل_دريفير_كويت": "splinter.driver.lxmldriver.LxmlDriver.quit",
    "سبلنتر_دريفير_لكسملدريفير_لكسمل_دريفير_هل_نص_بريسينت": "splinter.driver.lxmldriver.LxmlDriver.is_text_present",
    "سبلنتر_دريفير_لكسملدريفير_لكسمل_دريفير_هل_نص_نوت_بريسينت": "splinter.driver.lxmldriver.LxmlDriver.is_text_not_present",
    "سبلنتر_دريفير_لكسملدريفير_لكسمل_دريفير_ونتشيك": "splinter.driver.lxmldriver.LxmlDriver.uncheck",
    "سبلنتر_دريفير_لكسملدريفير_لكسمل_كونترول_يليمينت": "splinter.driver.lxmldriver.LxmlControlElement",
    "سبلنتر_دريفير_لكسملدريفير_لكسمل_كونترول_يليمينت_سيليكت": "splinter.driver.lxmldriver.LxmlControlElement.select",
    "سبلنتر_دريفير_لكسملدريفير_لكسمل_كونترول_يليمينت_فيل": "splinter.driver.lxmldriver.LxmlControlElement.fill",
    "سبلنتر_دريفير_لكسملدريفير_لكسمل_كونترول_يليمينت_كليك": "splinter.driver.lxmldriver.LxmlControlElement.click",
    "سبلنتر_دريفير_لكسملدريفير_لكسمل_لينك_يليمينت": "splinter.driver.lxmldriver.LxmlLinkElement",
    "سبلنتر_دريفير_لكسملدريفير_لكسمل_لينك_يليمينت_كليك": "splinter.driver.lxmldriver.LxmlLinkElement.click",
    "سبلنتر_دريفير_لكسملدريفير_لكسمل_يليمينت": "splinter.driver.lxmldriver.LxmlElement",
    "سبلنتر_دريفير_لكسملدريفير_لكسمل_يليمينت_جد_حسب_اسم": "splinter.driver.lxmldriver.LxmlElement.find_by_name",
    "سبلنتر_دريفير_لكسملدريفير_لكسمل_يليمينت_جد_حسب_تاج": "splinter.driver.lxmldriver.LxmlElement.find_by_tag",
    "سبلنتر_دريفير_لكسملدريفير_لكسمل_يليمينت_جد_حسب_قيمة": "splinter.driver.lxmldriver.LxmlElement.find_by_value",
    "سبلنتر_دريفير_لكسملدريفير_لكسمل_يليمينت_جد_حسب_كس": "splinter.driver.lxmldriver.LxmlElement.find_by_css",
    "سبلنتر_دريفير_لكسملدريفير_لكسمل_يليمينت_جد_حسب_كسباث": "splinter.driver.lxmldriver.LxmlElement.find_by_xpath",
    "سبلنتر_دريفير_لكسملدريفير_لكسمل_يليمينت_جد_حسب_نص": "splinter.driver.lxmldriver.LxmlElement.find_by_text",
    "سبلنتر_دريفير_لكسملدريفير_لكسمل_يليمينت_جد_حسب_يد": "splinter.driver.lxmldriver.LxmlElement.find_by_id",
    "سبلنتر_دريفير_لكسملدريفير_لكسمل_يليمينت_يملك_كلاس": "splinter.driver.lxmldriver.LxmlElement.has_class",
    "سبلنتر_دريفير_يليمينت_API": "splinter.driver.ElementAPI",
    "سبلنتر_دريفير_يليمينت_API_امسح": "splinter.driver.ElementAPI.clear",
    "سبلنتر_دريفير_يليمينت_API_تشيك": "splinter.driver.ElementAPI.check",
    "سبلنتر_دريفير_يليمينت_API_سكرينشوت": "splinter.driver.ElementAPI.screenshot",
    "سبلنتر_دريفير_يليمينت_API_سيليكت": "splinter.driver.ElementAPI.select",
    "سبلنتر_دريفير_يليمينت_API_فيل": "splinter.driver.ElementAPI.fill",
    "سبلنتر_دريفير_يليمينت_API_كليك": "splinter.driver.ElementAPI.click",
    "سبلنتر_دريفير_يليمينت_API_ماوس_اوت": "splinter.driver.ElementAPI.mouse_out",
    "سبلنتر_دريفير_يليمينت_API_ماوس_وفير": "splinter.driver.ElementAPI.mouse_over",
    "سبلنتر_دريفير_يليمينت_API_نوع": "splinter.driver.ElementAPI.type",
    "سبلنتر_دريفير_يليمينت_API_هل_فيسيبل": "splinter.driver.ElementAPI.is_visible",
    "سبلنتر_دريفير_يليمينت_API_هل_نوت_فيسيبل": "splinter.driver.ElementAPI.is_not_visible",
    "سبلنتر_دريفير_يليمينت_API_ونتشيك": "splinter.driver.ElementAPI.uncheck",
    "سبلنتر_دريفير_يليمينت_API_يملك_كلاس": "splinter.driver.ElementAPI.has_class",
    "سبلنتر_دريفير_يليمينت_بريسينت_يليمينت_بريسينت_ميكس_ين": "splinter.driver.element_present.ElementPresentMixIn",
    "سبلنتر_دريفير_يليمينت_بريسينت_يليمينت_بريسينت_ميكس_ين_هل_يليمينت_بريسينت_حسب_اسم": "splinter.driver.element_present.ElementPresentMixIn.is_element_present_by_name",
    "سبلنتر_دريفير_يليمينت_بريسينت_يليمينت_بريسينت_ميكس_ين_هل_يليمينت_بريسينت_حسب_تاج": "splinter.driver.element_present.ElementPresentMixIn.is_element_present_by_tag",
    "سبلنتر_دريفير_يليمينت_بريسينت_يليمينت_بريسينت_ميكس_ين_هل_يليمينت_بريسينت_حسب_قيمة": "splinter.driver.element_present.ElementPresentMixIn.is_element_present_by_value",
    "سبلنتر_دريفير_يليمينت_بريسينت_يليمينت_بريسينت_ميكس_ين_هل_يليمينت_بريسينت_حسب_كس": "splinter.driver.element_present.ElementPresentMixIn.is_element_present_by_css",
    "سبلنتر_دريفير_يليمينت_بريسينت_يليمينت_بريسينت_ميكس_ين_هل_يليمينت_بريسينت_حسب_كسباث": "splinter.driver.element_present.ElementPresentMixIn.is_element_present_by_xpath",
    "سبلنتر_دريفير_يليمينت_بريسينت_يليمينت_بريسينت_ميكس_ين_هل_يليمينت_بريسينت_حسب_نص": "splinter.driver.element_present.ElementPresentMixIn.is_element_present_by_text",
    "سبلنتر_دريفير_يليمينت_بريسينت_يليمينت_بريسينت_ميكس_ين_هل_يليمينت_بريسينت_حسب_يد": "splinter.driver.element_present.ElementPresentMixIn.is_element_present_by_id",
    "سبلنتر_دريفير_يليمينت_بريسينت_يليمينت_بريسينت_ميكس_ين_هل_يليمينت_نوت_بريسينت_حسب_اسم": "splinter.driver.element_present.ElementPresentMixIn.is_element_not_present_by_name",
    "سبلنتر_دريفير_يليمينت_بريسينت_يليمينت_بريسينت_ميكس_ين_هل_يليمينت_نوت_بريسينت_حسب_تاج": "splinter.driver.element_present.ElementPresentMixIn.is_element_not_present_by_tag",
    "سبلنتر_دريفير_يليمينت_بريسينت_يليمينت_بريسينت_ميكس_ين_هل_يليمينت_نوت_بريسينت_حسب_قيمة": "splinter.driver.element_present.ElementPresentMixIn.is_element_not_present_by_value",
    "سبلنتر_دريفير_يليمينت_بريسينت_يليمينت_بريسينت_ميكس_ين_هل_يليمينت_نوت_بريسينت_حسب_كس": "splinter.driver.element_present.ElementPresentMixIn.is_element_not_present_by_css",
    "سبلنتر_دريفير_يليمينت_بريسينت_يليمينت_بريسينت_ميكس_ين_هل_يليمينت_نوت_بريسينت_حسب_كسباث": "splinter.driver.element_present.ElementPresentMixIn.is_element_not_present_by_xpath",
    "سبلنتر_دريفير_يليمينت_بريسينت_يليمينت_بريسينت_ميكس_ين_هل_يليمينت_نوت_بريسينت_حسب_نص": "splinter.driver.element_present.ElementPresentMixIn.is_element_not_present_by_text",
    "سبلنتر_دريفير_يليمينت_بريسينت_يليمينت_بريسينت_ميكس_ين_هل_يليمينت_نوت_بريسينت_حسب_يد": "splinter.driver.element_present.ElementPresentMixIn.is_element_not_present_by_id",
    "سبلنتر_ريكويست_هاندلير_ستاتوس_كود_ستاتوس_كود": "splinter.request_handler.status_code.StatusCode",
    "سبلنتر_ريكويست_هاندلير_ستاتوس_كود_ستاتوس_كود_هل_سوكسيس": "splinter.request_handler.status_code.StatusCode.is_success",
    "سبلنتر_كوكي_ماناجير_كوكي_ماناجير_API": "splinter.cookie_manager.CookieManagerAPI",
    "سبلنتر_كوكي_ماناجير_كوكي_ماناجير_API_أضف": "splinter.cookie_manager.CookieManagerAPI.add",
    "سبلنتر_كوكي_ماناجير_كوكي_ماناجير_API_احذف": "splinter.cookie_manager.CookieManagerAPI.delete",
    "سبلنتر_كوكي_ماناجير_كوكي_ماناجير_API_احذف_كل": "splinter.cookie_manager.CookieManagerAPI.delete_all",
    "سبلنتر_كوكي_ماناجير_كوكي_ماناجير_API_كل": "splinter.cookie_manager.CookieManagerAPI.all",
    "سبلنتر_ميتا_ينهيريتيد_دوكس": "splinter.meta.InheritedDocs",
    "سبلنتر_يكسيبتيونس_دريفير_نوت_فاوند_خطأ": "splinter.exceptions.DriverNotFoundError",
    "سبلنتر_يكسيبتيونس_يليمينت_دويس_نوت_يكسيست": "splinter.exceptions.ElementDoesNotExist",
    "سبلنتر_يليمينت_قائمة_يليمينت_قائمة": "splinter.element_list.ElementList",
    "سبلنتر_يليمينت_قائمة_يليمينت_قائمة_هل_يمبتي": "splinter.element_list.ElementList.is_empty",
}

SPLINTER_CONSTS = {
}

IMPORT_MODULES = ['splinter', 'splinter.browser', 'splinter.config', 'splinter.cookie_manager', 'splinter.driver', 'splinter.driver.djangoclient', 'splinter.driver.element_present', 'splinter.driver.find_links', 'splinter.driver.flaskclient', 'splinter.driver.lxmldriver', 'splinter.element_list', 'splinter.exceptions', 'splinter.meta', 'splinter.request_handler.status_code']
IMPORT_CHECK = r"(?<![\w.])(?:splinter)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SPLINTER_HELP = [
    "# splinter - اختبار تطبيقات الويب",
]

_SPLINTER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _splinter_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SPLINTER_CONSTS:
        return SPLINTER_CONSTS[word]
    if word in SPLINTER_FUNCS:
        return SPLINTER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SPLINTER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SPLINTER_TOKEN.sub(_splinter_replace, text)
