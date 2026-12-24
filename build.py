# -*- coding: utf-8 -*-
"""Enjaz System — white SaaS preview builder (static, RTL, /ly + /eg)."""
import hashlib,os os, html

OUT = os.path.dirname(os.path.abspath(__file__))

MARK = '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round"><path d="M5 6h9M5 12h13M5 18h7"/><circle cx="18.5" cy="18" r="1.6" fill="#C5A059" stroke="none"/></svg>'

ICONS = {
 "bot": '<path d="M12 8V4H8"/><rect width="16" height="12" x="4" y="8" rx="2"/><path d="M2 14h2"/><path d="M20 14h2"/><path d="M15 13v2"/><path d="M9 13v2"/>',
 "cpu": '<rect x="4" y="4" width="16" height="16" rx="2"/><rect x="9" y="9" width="6" height="6"/><path d="M15 2v2"/><path d="M15 20v2"/><path d="M2 15h2"/><path d="M2 9h2"/><path d="M20 15h2"/><path d="M20 9h2"/><path d="M9 2v2"/><path d="M9 20v2"/>',
 "web": '<rect width="18" height="7" x="3" y="3" rx="1"/><rect width="9" height="7" x="3" y="14" rx="1"/><rect width="5" height="7" x="16" y="14" rx="1"/>',
 "check": '<path d="M20 6 9 17l-5-5"/>',
 "chev": '<path d="m6 9 6 6 6-6"/>',
 "chat": '<path d="M7.9 20A9 9 0 1 0 4 16.1L2 22Z"/>',
 "arrow": '<path d="M5 12h14"/><path d="m12 5 7 7-7 7"/>',
}

def icon(name, cls=""):
    return ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" '
            'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"%s>%s</svg>'
            % ((' class="%s"' % cls) if cls else "", ICONS[name]))

VER = hashlib.md5((open("assets/site.css","rb").read()+open("assets/site.js","rb").read())).hexdigest()[:8]

C = {}
C["ly"] = dict(
    code="ly", label="ليبيا", other="eg", other_label="مصر",
    cur="د.ل", wa="218931773632", wa_disp="+218 93 177 3632",
    city="طرابلس، ليبيا",
    title="إنجاز — نظام يرد على زباينك ويجيب طلباتك",
    desc="إنجاز بوت يرد على زباينك على واتساب في نفس اللحظة، ويجاوب أسئلتهم ويأكد الطلب. مواقع وبوتات ووكلاء لشغلك.",
    h1="زبونك يبعث.. وإحنا نردّوا",
    lead="إنجاز بوت يرد على زباينك على واتساب في نفس اللحظة، يجاوب على أسئلتهم ويأكد الطلب — وإنت مرتاح.",
    cta_trial="جرّب البوت مجانًا", cta_wa="تواصل واتساب",
    chat_title="إنجاز بوت", chat_state="متصل الآن",
    chat=[
      ("in", "مساء الخير، عندكم شوز مقاس ٤٢؟"),
      ("out", "مساء النور. موجود مقاس ٤٢ في اللون الأسود والأبيض. تحب نحجزهولك؟"),
      ("in", "حجزهولي الأسود"),
      ("out", "تم الحجز. الأسود مقاس ٤٢ باسمك، والتوصيل داخل طرابلس خلال يومين."),
    ],
    chat_ok="بعتنالك تأكيد الطلب على واتساب",
    services_h="تلات خدمات، منظومة واحدة",
    services_sub="كل خدمة تحلّ مشكلة واحدة بوضوح، وتشتغل مع الباقي.",
    services=[
      ("bot", "إنجاز بوت", "بوت واتساب يرد على زباينك ٢٤ ساعة: يجاوب على الأسئلة المتكررة، يحجز، ويأكد الطلب بلهجة زباينك."),
      ("cpu", "إنجاز إيجنت", "وكيل يشتغل على مهامك المتكررة: يتابع، يذكّر، ينسّق بين الشغل، ويوصلك بالنتيجة جاهزة."),
      ("web", "إنجاز ويب", "موقع سريع ونظيف يشرح خدمتك ويوصل الزائر لطلب واحد واضح، من غير زحمة ولا كلام فاضي."),
    ],
    steps_h="كيف يشتغل معاك",
    steps_sub="تلات خطوات، وتبدأ تشوف ردود على شغلك الحقيقي.",
    steps=[
      ("نسمع منك", "تحكيلنا عن شغلك، والأسئلة اللي بتتكرر من زباينك كل يوم."),
      ("نجهّز البوت", "نبني البوت على معلومات شغلك الحقيقية، ونجرّبه معاك قبل ما ينزل للزباين."),
      ("يشتغل ويجيب طلباتك", "يرد على واتساب، يجاوب، ويحجز — وإنت تتابع من مكانك."),
    ],
    plans_h="باقات واضحة، من غير مفاجآت",
    plans_sub="الأسعار بالدينار الليبي، شهريًا، وتقدر تغيّر الباقة في أي وقت.",
    plans=[
      ("انطلاقة", "10,000 رد شهريًا", "799", None),
      ("نمو", "15,000 رد شهريًا", "999", None),
      ("احتراف", "25,000 رد شهريًا", "1,350", "الأنسب"),
      ("أعمال", "60,000 رد شهريًا", "2,500", None),
    ],
    plan_cta="اطلب الباقة",
    sites_h="مواقع إلكترونية (شراء)",
    sites_note="ملكك، مرة واحدة.",
    sites=[
      ("تعريفي", "599", "صفحة واحدة تعرّف بخدمتك وتخلي الزبون يتواصل معاك."),
      ("تفاعلي", "1,799", "موقع كامل بأقسام وصفحات، وطلب مباشر من الموقع."),
      ("مخصص", None, "حسب احتياج مشروعك: صفحات ووظايف على قياس شغلك."),
    ],
    rental_h="مش لازم تشري.. أجّر موقعك",
    rental_p="نفس الموقع، بإيجار شهري، وتبدأ من غير مبلغ كبير في الأول.",
    rental_rows=[("تعريفي", "99", "شهريًا"), ("تفاعلي", "299", "شهريًا")],
    rental_note="أول دفعة 3 شهور مقدم.",
    faq_h="أسئلة شائعة",
    faq=[
      ("البوت بيرد على أي أسئلة؟", "على أسئلة شغلك اللي نجهّزها معاك: الأسعار، المواعيد، التوفّر، التوصيل، وأي حاجة بتتكرر كل يوم."),
      ("لو الزبون سأل حاجة صعبة أو زعلان؟", "البوت بيحوّل المحادثة ليك على طول، وإنت تكمّل بنفسك من غير ما الزبون يحس إنه اتعلّق."),
      ("التجربة المجانية كيف تشتغل؟", "تجرّب البوت على شغلك قبل ما تدفع، وتشوف ردوده بنفسك، وبعدها تقرر."),
      ("الباقات فيها التزام؟", "الباقات شهرية. تكمّل أو توقف في أي وقت، من غير عقد طويل."),
      ("الموقع بيشتغل على الموبايل؟", "نعم. الموقع بيتبني للموبايل أول، وبعدها للكمبيوتر."),
      ("الموقع بيتسلّم إمتى؟", "بنحدد معاك مدة التسليم قبل ما نبدأ، ومفيش شغل بيبدأ قبل الاتفاق على كل حاجة."),
    ],
    band_h="جرّب إنجاز على شغلك",
    band_p="ابعتلنا على واتساب أو جرّب البوت مجانًا، وإحنا نكمّل معاك خطوة بخطوة.",
    band_wa="واتساب مباشر",
    ftr_tag="نظام واحد يرد على زباينك، يجاوب، ويحجز — وإنت مرتاح.",
    ftr_cols=[("الخدمات", [("إنجاز بوت", "#services"), ("إنجاز إيجنت", "#services"), ("إنجاز ويب", "#services")]),
              ("الشركة", [("طريقة العمل", "#how"), ("الأسعار", "#pricing"), ("أسئلة شائعة", "#faq")]),
              ("تواصل", [("واتساب", None), ("جرّب البوت مجانًا", "trial/")])],
    trial_h="جرّب البوت مجانًا",
    trial_p="سيب بياناتك، وإحنا نجهّزلك تجربة على شغلك ونكلّمك على واتساب.",
    trial_fields=[("الاسم", "name", "text", "name"), ("رقم واتساب", "phone", "tel", "tel"), ("نوع شغلك", "business", "text", "organization")],
    trial_msg="اكتبلنا أي حاجة تحب البوت يرد عليها",
    trial_btn="ابعت وابدأ التجربة",
    trial_hint="بالضغط على الزر، بنفتحلك واتساب برسالة جاهزة فيها بياناتك — من غير أي تسجيل.",
    trial_wa="أو كلّمنا على واتساب مباشرة",
    trial_side=[("تجربة على شغلك الحقيقي", "مش ردود جاهزة. البوت بيشتغل على أسئلة زباينك إنت."), ("من غير التزام", "تجرّب، وتشوف، وبعدها تقرر."), ("بلهجة زباينك", "ليبية طبيعية، زي ما زبونك بيتكلم.")],
)
C["eg"] = dict(
    code="eg", label="مصر", other="ly", other_label="ليبيا",
    cur="ج", wa="201094883632", wa_disp="+20 109 488 3632",
    city="القاهرة، مصر",
    title="إنجاز — نظام يرد على زباينك ويجيب طلباتك",
    desc="إنجاز بوت بيرد على زباينك على واتساب في نفس اللحظة، ويجاوب أسئلتهم ويأكد الطلب. مواقع وبوتات ووكلاء لشغلك.",
    h1="زبونك بيبعت.. وإحنا بنرد",
    lead="إنجاز بوت بيرد على زباينك على واتساب في نفس اللحظة، يجاوب أسئلتهم ويأكد الطلب — وانت مرتاح.",
    cta_trial="جرّب البوت مجانًا", cta_wa="تواصل واتساب",
    chat_title="إنجاز بوت", chat_state="متصل الآن",
    chat=[
      ("in", "مساء الخير، عندكم كوتشي مقاس ٤٢؟"),
      ("out", "مساء النور. موجود مقاس ٤٢ بالأسود والأبيض. تحب أحجزهولك؟"),
      ("in", "احجزهولي الأسود"),
      ("out", "تم الحجز. الأسود مقاس ٤٢ باسمك، والتوصيل داخل القاهرة خلال يومين."),
    ],
    chat_ok="بعتناالك تأكيد الطلب على واتساب",
    services_h="تلاتة خدمات، منظومة واحدة",
    services_sub="كل خدمة بتحل مشكلة واحدة بوضوح، وبتشتغل مع الباقي.",
    services=[
      ("bot", "إنجاز بوت", "بوت واتساب بيرد على زباينك ٢٤ ساعة: بيجاوب على الأسئلة المتكررة، بيحجز، وبيأكد الطلب بلهجة زباينك."),
      ("cpu", "إنجاز إيجنت", "وكيل بيشتغل على مهامك المتكررة: بيتابع، بيفكّرك، بينسّق بين الشغل، وبيوصلك بالنتيجة جاهزة."),
      ("web", "إنجاز ويب", "موقع سريع ونضيف بيشرح خدمتك وبيوصّل الزاير لطلب واحد واضح، من غير زحمة ولا كلام فاضي."),
    ],
    steps_h="بيشتغل معاك إزاي",
    steps_sub="تلات خطوات، وتبدأ تشوف ردود على شغلك الحقيقي.",
    steps=[
      ("بنسمع منك", "بتحكيلنا عن شغلك، والأسئلة اللي بتتكرر من زباينك كل يوم."),
      ("بنجهّز البوت", "بنبني البوت على معلومات شغلك الحقيقية، وبنجرّبه معاك قبل ما ينزل للزباين."),
      ("بيشتغل ويجيب طلباتك", "بيرد على واتساب، بيجاوب، وبيحجز — وانت بتتابع من مكانك."),
    ],
    plans_h="باقات واضحة، من غير مفاجآت",
    plans_sub="الأسعار بالجنيه المصري، شهريًا، وتقدر تغيّر الباقة في أي وقت.",
    plans=[
      ("انطلاقة", "10,000 رد شهريًا", "3,000", None),
      ("نمو", "15,000 رد شهريًا", "3,900", None),
      ("احتراف", "25,000 رد شهريًا", "5,000", "الأنسب"),
      ("أعمال", "60,000 رد شهريًا", "10,000", None),
    ],
    plan_cta="اطلب الباقة",
    sites_h="مواقع إلكترونية (شراء)",
    sites_note="ملكك، مرة واحدة.",
    sites=[
      ("تعريفي", "2,699", "صفحة واحدة بتعرّف بخدمتك وبتخلي الزبون يتواصل معاك."),
      ("تفاعلي", "7,999", "موقع كامل بأقسام وصفحات، وطلب مباشر من الموقع."),
      ("مخصص", None, "حسب احتياج مشروعك: صفحات ووظايف على قياس شغلك."),
    ],
    rental_h="مش لازم تشتري.. أجّر موقعك",
    rental_p="نفس الموقع، بإيجار شهري، وتبدأ من غير مبلغ كبير في الأول.",
    rental_rows=[("تعريفي", "449", "شهريًا"), ("تفاعلي", "1,299", "شهريًا")],
    rental_note="أول دفعة 3 شهور مقدم.",
    faq_h="أسئلة شائعة",
    faq=[
      ("البوت بيرد على أي أسئلة؟", "على أسئلة شغلك اللي بنجهّزها معاك: الأسعار، المواعيد، التوفّر، التوصيل، وأي حاجة بتتكرر كل يوم."),
      ("لو الزبون سأل حاجة صعبة أو زعلان؟", "البوت بيحوّل المحادثة ليك على طول، وانت بتكمّل بنفسك من غير ما الزبون يحس إنه اتعلّق."),
      ("التجربة المجانية بتشتغل إزاي؟", "بتجرّب البوت على شغلك قبل ما تدفع، وبتشوف ردوده بنفسك، وبعدها تقرر."),
      ("الباقات فيها التزام؟", "الباقات شهرية. بتكمّل أو بتوقف في أي وقت، من غير عقد طويل."),
      ("الموقع بيشتغل على الموبايل؟", "أيوه. الموقع بيتبني للموبايل الأول، وبعدها للكمبيوتر."),
      ("الموقع بيتسلّم إمتى؟", "بنحدد معاك مدة التسليم قبل ما نبدأ، ومفيش شغل بيبدأ قبل الاتفاق على كل حاجة."),
    ],
    band_h="جرّب إنجاز على شغلك",
    band_p="ابعتلنا على واتساب أو جرّب البوت مجانًا، وإحنا بنكمّل معاك خطوة بخطوة.",
    band_wa="واتساب مباشر",
    ftr_tag="نظام واحد بيرد على زباينك، بيجاوب، وبيحجز — وانت مرتاح.",
    ftr_cols=[("الخدمات", [("إنجاز بوت", "#services"), ("إنجاز إجنت", "#services"), ("إنجاز ويب", "#services")]),
              ("الشركة", [("طريقة العمل", "#how"), ("الأسعار", "#pricing"), ("أسئلة شائعة", "#faq")]),
              ("تواصل", [("واتساب", None), ("جرّب البوت مجانًا", "trial/")])],
    trial_h="جرّب البوت مجانًا",
    trial_p="سيب بياناتك، وإحنا بنجهّزلك تجربة على شغلك وبنكلّمك على واتساب.",
    trial_fields=[("الاسم", "name", "text", "name"), ("رقم واتساب", "phone", "tel", "tel"), ("نوع شغلك", "business", "text", "organization")],
    trial_msg="اكتبلنا أي حاجة تحب البوت يرد عليها",
    trial_btn="ابعت وابدأ التجربة",
    trial_hint="بالضغط على الزر، بنفتحلك واتساب برسالة جاهزة فيها بياناتك — من غير أي تسجيل.",
    trial_wa="أو كلّمنا على واتساب مباشرة",
    trial_side=[("تجربة على شغلك الحقيقي", "مش ردود جاهزة. البوت بيشتغل على أسئلة زباينك انت."), ("من غير التزام", "بتجرّب، وبتشوف، وبعدها بتقرر."), ("بلهجة زباينك", "مصرية طبيعية، زي ما زبونك بيتكلم.")],
)

def switch(c, base, current):
    def a(code, label):
        cur = ' aria-current="true"' if code == current else ''
        return '<a href="%s%s/"%s>%s</a>' % (base, code, cur, label)
    return '<div class="switch" role="group" aria-label="اختيار البلد">%s%s</div>' % (
        a("ly", "ليبيا"), a("eg", "مصر"))

def head(c, base, canonical_extra=""):
    return f"""<!doctype html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{c['title']}</title>
<meta name="description" content="{c['desc']}">
<meta name="theme-color" content="#FFFFFF">
<link rel="icon" href="{base}assets/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Arabic:wght@400;500;600&family=Readex+Pro:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{base}assets/site.css?v={VER}">
{canonical_extra}</head>
<body>"""

def _m(s):
    return s.replace("{MARK}", MARK)

def header(c, base):
    nav = "".join('<a href="#%s">%s</a>' % (i, t) for i, t in
                  [("services", "الخدمات"), ("how", "طريقة العمل"), ("pricing", "الأسعار"), ("faq", "الأسئلة")])
    return f"""<header class="hdr">
  <div class="wrap hdr-in">
    <a class="brand" href="{base}{c['code']}/"><span class="brand-mark" aria-hidden="true">{MARK}</span><span>إنجاز</span></a>
    <nav class="nav">{nav}</nav>
    <div class="hdr-actions">
      {switch(c, base, c['code'])}
      <a class="btn btn-primary btn-sm" href="{base}trial/">جرّب البوت مجانًا</a>
    </div>
  </div>
</header>"""

def hero(c, base):
    bubbles = ""
    for kind, text in c["chat"]:
        bubbles += '<div class="bubble %s">%s</div>' % ("b-in" if kind == "in" else "b-out", text)
    return f"""<section class="hero">
  <div class="wrap hero-grid">
    <div>
      <span class="eyebrow"><i></i> نظام إنجاز</span>
      <h1>{c['h1']}</h1>
      <p class="lead">{c['lead']}</p>
      <div class="hero-cta">
        <a class="btn btn-primary" href="{base}trial/">جرّب البوت مجانًا</a>
        <a class="btn btn-ghost" href="https://wa.me/{c['wa']}" target="_blank" rel="noopener">تواصل واتساب</a>
      </div>
    </div>
    <figure class="chat" aria-label="معاينة محادثة إنجاز بوت">
      <div class="chat-top"><span class="dot"></span><b>{c['chat_title']}</b><span>· {c['chat_state']}</span></div>
      <div class="chat-body">
        {bubbles}
        <div class="b-ok">{icon('check')}<span>{c['chat_ok']}</span></div>
      </div>
    </figure>
  </div>
</section>"""

def services(c):
    cards = "".join(f"""<article class="card">
      <div class="icon-box">{icon(ic)}</div>
      <h3>{t}</h3>
      <p>{d}</p>
    </article>""" for ic, t, d in c["services"])
    return f"""<section class="section alt" id="services">
  <div class="wrap">
    <div class="sec-head"><h2>{c['services_h']}</h2><p class="sec-sub">{c['services_sub']}</p></div>
    <div class="cards3">{cards}</div>
  </div>
</section>"""

def steps(c):
    items = "".join(f"""<div class="step">
      <div class="step-n">{n:02d}</div>
      <h3>{t}</h3>
      <p>{d}</p>
    </div>""" for n, (t, d) in enumerate(c["steps"], start=1))
    return f"""<section class="section" id="how">
  <div class="wrap">
    <div class="sec-head"><h2>{c['steps_h']}</h2><p class="sec-sub">{c['steps_sub']}</p></div>
    <div class="steps">{items}</div>
  </div>
</section>"""

def pricing(c):
    plans = ""
    for name, replies, price, badge in c["plans"]:
        cls = "plan best" if badge else "plan"
        b = '<span class="badge">%s</span>' % badge if badge else ""
        plans += f"""<article class="{cls}">{b}
      <div class="plan-name">{name}</div>
      <div class="plan-replies">{replies}</div>
      <div class="price num">{price} <small>{c['cur']} / شهريًا</small></div>
      <a class="btn btn-primary btn-block" href="https://wa.me/{c['wa']}?text={html.escape('عايز أطلب باقة ' + name)}" target="_blank" rel="noopener">{c['plan_cta']}</a>
    </article>"""
    sites = ""
    for name, price, desc in c["sites"]:
        pr = (f'<div class="price num">{price} <small>{c["cur"]}</small></div>' if price
              else '<div class="price num" style="font-size:21px">حسب احتياج مشروعك</div>')
        sites += f"""<article class="site">
      <div class="plan-name">{name}</div>
      {pr}
      <p>{desc}</p>
    </article>"""
    rows = "".join(f'<div class="rental-row"><span>{name}</span><strong class="num">{p} <span style="font-size:14px;font-weight:400">{c["cur"]}</span></strong><span>{per}</span></div>'
                   for name, p, per in c["rental_rows"])
    return f"""<section class="section alt" id="pricing">
  <div class="wrap">
    <div class="sec-head"><h2>{c['plans_h']}</h2><p class="sec-sub">{c['plans_sub']}</p></div>
    <div class="plans">{plans}</div>
    <div class="h3-row"><h3>{c['sites_h']}</h3><span>{c['sites_note']}</span></div>
    <div class="sites">{sites}</div>
    <div class="rental">
      <div>
        <h3>{c['rental_h']}</h3>
        <p>{c['rental_p']}</p>
      </div>
      <div>
        <div class="rental-rows">{rows}</div>
        <div class="rental-note">{c['rental_note']}</div>
      </div>
    </div>
  </div>
</section>"""

def faq(c):
    items = "".join(f"""<details>
      <summary>{q}{icon('chev')}</summary>
      <div class="a">{a}</div>
    </details>""" for q, a in c["faq"])
    return f"""<section class="section" id="faq">
  <div class="wrap">
    <div class="sec-head"><h2>{c['faq_h']}</h2></div>
    <div class="faq">{items}</div>
  </div>
</section>"""

def band(c, base):
    return f"""<section class="section" id="contact">
  <div class="wrap">
    <div class="band">
      <h2>{c['band_h']}</h2>
      <p>{c['band_p']}</p>
      <div class="hero-cta">
        <a class="btn btn-primary" href="https://wa.me/{c['wa']}" target="_blank" rel="noopener">{icon('chat')} {c['band_wa']}</a>
        <a class="btn btn-ghost" href="{base}trial/">جرّب البوت مجانًا</a>
      </div>
      <div class="wa-num num"><span class="ltr">{c['wa_disp']}</span></div>
    </div>
  </div>
</section>"""

def footer(c, base):
    cols = ""
    for title, links in c["ftr_cols"]:
        lis = ""
        for label, href in links:
            if href is None:
                lis += f'<a href="https://wa.me/{c["wa"]}" target="_blank" rel="noopener">{label}</a>'
            elif href.startswith("#"):
                lis += f'<a href="{href}">{label}</a>'
            else:
                lis += f'<a href="{base}{href}">{label}</a>'
        cols += f"<div><h4>{title}</h4>{lis}</div>"
    return f"""<footer class="ftr">
  <div class="wrap">
    <div class="ftr-grid">
      <div>
        <a class="brand" href="{base}{c['code']}/"><span class="brand-mark" aria-hidden="true">{MARK}</span><span>إنجاز</span></a>
        <p class="tag">{c['ftr_tag']}</p>
        <p class="tag" style="margin-top:10px">{c['city']}</p>
      </div>
      {cols}
    </div>
    <div class="ftr-btm">
      <span>© 2026 إنجاز — كل الحقوق محفوظة.</span>
      {switch(c, base, c['code'])}
    </div>
  </div>
</footer>
</body>
</html>"""

def region_page(c, base, redirect_script=""):
    body = header(c, base) + hero(c, base) + services(c) + steps(c) + pricing(c) + faq(c) + band(c, base) + footer(c, base)
    if redirect_script:
        body = body.replace("</body>", redirect_script + "\n</body>")
    return _m(head(c, base, canonical_extra="") + body)

def trial_page(c, base):
    fields = ""
    for label, name, typ, ac in c["trial_fields"]:
        fields += f"""<div class="field">
        <label for="{name}">{label}</label>
        <input id="{name}" name="{name}" type="{typ}" autocomplete="{ac}" required>
      </div>"""
    side = "".join(f"<div>{icon('check')}<span><b style=\"color:var(--navy);font-weight:500\">{t}</b> — {d}</span></div>"
                   for t, d in c["trial_side"])
    page = f"""{head(c, base)}
{header(c, base)}
<main class="wrap trial-wrap">
  <div>
    <span class="eyebrow"><i></i> تجربة مجانية</span>
    <h1 style="font-size:clamp(28px,3.4vw,40px)">{c['trial_h']}</h1>
    <p class="lead" style="font-size:16px">{c['trial_p']}</p>
    <div class="trial-list">{side}</div>
    <p style="margin-top:26px;font-size:14px;color:var(--muted)">{c['trial_wa']}: <a class="num ltr" style="color:var(--navy)" href="https://wa.me/{c['wa']}" target="_blank" rel="noopener">{c['wa_disp']}</a></p>
  </div>
  <form class="form-card" id="trial-form" novalidate>
    {fields}
    <div class="field">
      <label for="note">{c['trial_msg']}</label>
      <textarea id="note" name="note" rows="3"></textarea>
    </div>
    <button class="btn btn-primary btn-block" type="submit">{c['trial_btn']}</button>
    <p class="hint">{c['trial_hint']}</p>
  </form>
</main>
<footer class="ftr" style="margin-top:0">
  <div class="wrap">
    <div class="ftr-btm" style="border-top:0;margin-top:0;padding-top:0">
      <span>© 2026 إنجاز — كل الحقوق محفوظة.</span>
      {switch(c, base, c['code'])}
    </div>
  </div>
</footer>
<script>window.ENJAZ_WA="{c['wa']}";</script>
<script src="{base}assets/site.js?v={VER}"></script>
</body>
</html>"""
    return _m(page)

REDIRECT = """<script>
(function(){
  try{
    var r = localStorage.getItem('enjaz_region');
    var base = '';
    if(r === 'eg' || r === 'ly'){ location.replace(base + r + '/'); return; }
    var tz = '';
    try { tz = Intl.DateTimeFormat().resolvedOptions().timeZone || ''; } catch(e){}
    location.replace(base + (tz === 'Africa/Cairo' ? 'eg' : 'ly') + '/');
  }catch(e){}
})();
</script>"""

def write(path, content):
    full = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(content)
    print("wrote", path, len(content.encode("utf-8")), "bytes")

write("ly/index.html", region_page(C["ly"], "../"))
write("eg/index.html", region_page(C["eg"], "../"))
write("index.html", region_page(C["ly"], "", REDIRECT))
write("trial/index.html", trial_page(C["ly"], "../"))
write("eg/trial/index.html", trial_page(C["eg"], "../../"))
write("404.html", region_page(C["ly"], "/"))
