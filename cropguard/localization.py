"""UI and Agronomic Localization Engine for CropGuard AI.
Supports English, Hindi (हिंदी), and Marathi (मराठी).
"""

from __future__ import annotations

from typing import Any
import streamlit as st

# Global UI Translations
UI_TRANSLATIONS: dict[str, dict[str, str]] = {
    "en": {
        "app_title": "CropGuard AI",
        "app_subtitle": "Intelligent Crop Disease Detection & Management System",
        "settings": "⚙️ Settings / settings",
        "expert_mode": "Expert Mode",
        "expert_help": "Shows model class names, spread conditions, and expanded predictions.",
        "city_input": "City (weather)",
        "city_help": "Optional — enables weather-based disease risk alerts.",
        "city_placeholder": "e.g. Pune, Mumbai",
        "sys_status": "System Status",
        "model": "Model",
        "classes": "Classes",
        "kb_entries": "Knowledge Base",
        "weather_api": "Weather API",
        "user_rating": "User Rating",
        "features": "✨ Plantix & Agrio Features",
        "photo_quality": "Photo Quality Check",
        "treatment_plan": "7-Day Treatment Plan",
        "urgency_score": "Urgency Score",
        "cost_estimator": "Cost Estimator",
        "json_export": "JSON Export",
        "ndvi_feed": "NDVI Satellite Feed",
        "scouting_log": "Workgroup Scouting Log",
        "quick_crop_guide": "Quick crop guide (optional)",
        "quick_crop_help": "Shows photography tips before you scan.",
        "general": "— General —",
        "upload_leaf": "📷 Upload Leaf Image",
        "upload_help": "Supported: JPG, PNG · Max 12 MB",
        "drag_drop": "Drag & drop or click to upload",
        "upload_instructions": "Use clear, well-lit close-up photos of a single affected leaf.",
        "analyzing": "Analysing leaf image…",
        "analyze_btn": "🔍 Analyse Disease",
        "results_appear": "Results appear here after analysis",
        "upload_first": "Upload → check photo quality → Analyse",
        "low_quality_warn": "Low photo quality — you can still analyse, but accuracy may drop.",
        "photo_poor_warn": "Photo may be too poor for reliable AI diagnosis — consider retaking.",
        "fetching_weather": "Fetching weather…",
        "weather_disabled": "Weather disabled. Add OPENWEATHER_API_KEY to secrets.",
        "weather_failed": "Could not fetch weather — check the city name.",
        "very_low_conf": "Very low confidence. Try a clearer, closer photo.",
        "low_conf": "Low confidence. Consider retaking the photo with better lighting.",
        "mod_conf": "Moderate confidence. Verify symptoms below before treatment.",
        "save_history_fail": "Could not save to history: ",
        "action_priority": "Action Priority",
        "crop": "Crop",
        "disease": "Disease",
        "cause": "Cause",
        "severity": "Severity",
        "confidence": "Confidence",
        "healthy_msg": "Your plant looks healthy.",
        "prescriptions": "💊 Plantix Remedies",
        "chemical_tab": "🧪 Chemical Treatment",
        "organic_tab": "🌿 Organic Alternatives",
        "prevention_tab": "🛡️ Prevention Steps",
        "cost_panel_title": "💰 Treatment Cost Estimator (₹)",
        "field_size": "Field size",
        "cost_per_cycle": "Estimated spray cost",
        "cost_note": "Indicative cost per unit per spray cycle. Actual prices vary by brand and region.",
        "similar_diseases": "🔀 Similar / Confusable Diseases",
        "top_predictions": "📊 Top 3 Predictions",
        "expert_class": "Model class",
        "feedback_title": "Was this diagnosis helpful?",
        "fb_yes": "👍 Yes",
        "fb_no": "👎 Not really",
        "fb_thanks": "Thanks for your feedback!",
        "fb_try_again": "Try a clearer photo or compare similar diseases in the Library tab.",
        "export_json_btn": "⬇️ Export JSON Report",
        "generate_pdf_btn": "📄 Generate PDF",
        "download_pdf_btn": "⬇️ Download PDF",
        "generating_pdf": "Generating PDF…",
        "pdf_error": "PDF error: ",
        "scan_history_title": "📋 Scan History",
        "no_scans": "No scans yet. Analyse a leaf in the Detection tab first.",
        "export_csv_btn": "⬇️ Export CSV",
        "clear_history_btn": "🗑️ Clear History",
        "cleared_scans": "Cleared scans.",
        "disease_library_title": "📚 Disease Library",
        "search_label": "Search",
        "search_placeholder": "e.g. tomato, blight, fungal…",
        "type_label": "Type",
        "all_types": "All",
        "full_details": "View full details",
        "no_match": "No diseases match your search.",
        "symptoms": "Symptoms",
        "medicines": "Medicines",
        "prevention": "Prevention",
        "do_not": "DO NOT / काय करू नये",
        "compare_title": "⚖️ Compare Diseases",
        "compare_subtitle": "Compare two diseases side-by-side — useful when symptoms look similar.",
        "select_diff": "Select two different diseases to compare.",
        "quick_diff": "🔍 Quick Differences",
        "same_crop_warn": "Select two different diseases to compare.",
        "about_title": "ℹ️ About CropGuard AI",
        "ndvi_title": "🛰️ NDVI Vegetation Health Map (Agrio-styled)",
        "ndvi_subtitle": "Hyperlocal precision drone & satellite imagery analysis of farm sectors.",
        "plot_status": "Plot Status",
        "scouting_title": "📋 Workgroup Scouting & Operations Log",
        "scouting_subtitle": "Precision farming task logs shared among agronomists and operators.",
        "assigned": "Assigned",
        "completed": "Completed",
        "pending": "Pending",
        "water_risk_extreme": "🚨 Pathogen Propagation Risk Index (Extreme)",
        "water_risk_warning": "⚠️ Pathogen Propagation Risk Index (Warning)",
        "weather_temp": "Temperature",
        "weather_humidity": "Humidity",
        "weather_cond": "Condition",
        "weather_city": "City",
        "active_model": "Active Model"
    },
    "hi": {
        "app_title": "क्रॉपगार्ड AI",
        "app_subtitle": "बुद्धिमान फसल रोग पहचान और प्रबंधन प्रणाली",
        "settings": "⚙️ सेटिंग्स",
        "expert_mode": "विशेषज्ञ मोड",
        "expert_help": "मॉडल क्लास का नाम, फैलने की स्थिति और विस्तृत पूर्वानुमान दिखाता है।",
        "city_input": "शहर (मौसम)",
        "city_help": "वैकल्पिक — मौसम-आधारित बीमारी जोखिम अलर्ट सक्षम करता है।",
        "city_placeholder": "उदा. पुणे, मुंबई",
        "sys_status": "सिस्टम की स्थिति",
        "model": "मॉडल",
        "classes": "वर्ग (Classes)",
        "kb_entries": "ज्ञानकोश (Knowledge Base)",
        "weather_api": "मौसम API",
        "user_rating": "उपयोगकर्ता संतुष्टि",
        "features": "✨ प्लैंटिक्स और एग्रियो फीचर्स",
        "photo_quality": "फोटो गुणवत्ता जांच",
        "treatment_plan": "7-दिवसीय उपचार योजना",
        "urgency_score": "आपातकालीन स्कोर",
        "cost_estimator": "लागत कैलकुलेटर",
        "json_export": "JSON रिपोर्ट निर्यात",
        "ndvi_feed": "NDVI सैटेलाइट फीड",
        "scouting_log": "वर्कग्रुप स्काउटिंग लॉग",
        "quick_crop_guide": "त्वरित फसल गाइड (वैकल्पिक)",
        "quick_crop_help": "स्कैन करने से पहले फोटोग्राफी टिप्स दिखाता है।",
        "general": "— सामान्य —",
        "upload_leaf": "📷 पत्ती की छवि अपलोड करें",
        "upload_help": "समर्थित प्रारूप: JPG, PNG · अधिकतम 12 MB",
        "drag_drop": "खींचें और छोड़ें या अपलोड करने के लिए क्लिक करें",
        "upload_instructions": "एक ही प्रभावित पत्ती की स्पष्ट, अच्छी रोशनी वाली क्लोज़-अप फ़ोटो का उपयोग करें।",
        "analyzing": "पत्ती की छवि का विश्लेषण किया जा रहा है…",
        "analyze_btn": "🔍 रोग का विश्लेषण करें",
        "results_appear": "विश्लेषण के बाद परिणाम यहाँ दिखाई देंगे",
        "upload_first": "अपलोड करें → फोटो गुणवत्ता जांचें → विश्लेषण करें",
        "low_quality_warn": "कम फोटो गुणवत्ता — आप अभी भी विश्लेषण कर सकते हैं, लेकिन सटीकता कम हो सकती है।",
        "photo_poor_warn": "विश्वसनीय निदान के लिए फोटो बहुत खराब हो सकती है — पुनः फ़ोटो लेने पर विचार करें।",
        "fetching_weather": "मौसम की जानकारी प्राप्त की जा रही है…",
        "weather_disabled": "मौसम सेवा बंद है। Secrets में OPENWEATHER_API_KEY जोड़ें।",
        "weather_failed": "मौसम की जानकारी नहीं मिली — शहर का नाम जांचें।",
        "very_low_conf": "बहुत कम आत्मविश्वास। एक स्पष्ट और नज़दीकी फ़ोटो लें।",
        "low_conf": "कम आत्मविश्वास। बेहतर रोशनी के साथ फ़ोटो लेने पर विचार करें।",
        "mod_conf": "सामान्य आत्मविश्वास। उपचार से पहले नीचे दिए गए लक्षणों की पुष्टि करें।",
        "save_history_fail": "इतिहास में सहेज नहीं सके: ",
        "action_priority": "कार्रवाई प्राथमिकता",
        "crop": "फसल",
        "disease": "रोग",
        "cause": "कारण",
        "severity": "तीव्रता",
        "confidence": "आत्मविश्वास",
        "healthy_msg": "आपकी फसल स्वस्थ दिख रही है।",
        "prescriptions": "💊 प्लैंटिक्स उपचार नुस्खे",
        "chemical_tab": "🧪 रासायनिक उपचार",
        "organic_tab": "🌿 जैविक विकल्प",
        "prevention_tab": "🛡️ रोकथाम के कदम",
        "cost_panel_title": "💰 उपचार लागत अनुमानक (₹)",
        "field_size": "खेत का आकार",
        "cost_per_cycle": "अनुमानित छिड़काव लागत",
        "cost_note": "प्रति छिड़काव चक्र केवल सांकेतिक लागत। वास्तविक कीमतें ब्रांड और क्षेत्र के अनुसार भिन्न हो सकती हैं।",
        "similar_diseases": "🔀 समान / भ्रमित करने वाले रोग",
        "top_predictions": "📊 शीर्ष 3 भविष्यवाणियां",
        "expert_class": "मॉडल वर्ग",
        "feedback_title": "क्या यह निदान मददगार था?",
        "fb_yes": "👍 हाँ",
        "fb_no": "👎 नहीं",
        "fb_thanks": "आपकी प्रतिक्रिया के लिए धन्यवाद!",
        "fb_try_again": "स्पष्ट फ़ोटो आज़माएं या लाइब्रेरी टैब में समान बीमारियों की तुलना करें।",
        "export_json_btn": "⬇️ JSON रिपोर्ट डाउनलोड करें",
        "generate_pdf_btn": "📄 PDF उत्पन्न करें",
        "download_pdf_btn": "⬇️ PDF डाउनलोड करें",
        "generating_pdf": "PDF बनाई जा रही है…",
        "pdf_error": "PDF त्रुटि: ",
        "scan_history_title": "📋 स्कैन का इतिहास",
        "no_scans": "अभी तक कोई स्कैन नहीं। पहले डिटेक्शन टैब में विश्लेषण करें।",
        "export_csv_btn": "⬇️ CSV निर्यात करें",
        "clear_history_btn": "🗑️ इतिहास साफ़ करें",
        "cleared_scans": "इतिहास साफ़ किया गया।",
        "disease_library_title": "📚 रोग संदर्भ पुस्तकालय",
        "search_label": "खोजें",
        "search_placeholder": "उदा. टमाटर, झुलसा, कवक…",
        "type_label": "प्रकार",
        "all_types": "सभी",
        "full_details": "पूरा विवरण देखें",
        "no_match": "आपकी खोज से मेल खाता कोई रोग नहीं मिला।",
        "symptoms": "बीमारी के लक्षण",
        "medicines": "दवाएं",
        "prevention": "रोकथाम के उपाय",
        "do_not": "क्या न करें",
        "compare_title": "⚖️ रोगों की तुलना करें",
        "compare_subtitle": "दो रोगों की साथ-साथ तुलना करें — विशेष रूप से तब उपयोगी जब लक्षण समान दिखें।",
        "select_diff": "तुलना करने के लिए दो अलग-अलग रोगों का चयन करें।",
        "quick_diff": "🔍 त्वरित अंतर",
        "same_crop_warn": "तुलना के लिए दो अलग रोग चुनें।",
        "about_title": "ℹ️ क्रॉपगार्ड AI के बारे में",
        "ndvi_title": "🛰️ NDVI वनस्पति स्वास्थ्य मानचित्र (एग्रियो शैली)",
        "ndvi_subtitle": "कृषि क्षेत्रों का सटीक ड्रोन और सैटेलाइट इमेजरी विश्लेषण।",
        "plot_status": "प्लॉट की स्थिति",
        "scouting_title": "📋 वर्कग्रुप स्काउटिंग और ऑपरेशन्स लॉग",
        "scouting_subtitle": "कृषिविदों और ऑपरेटरों के बीच साझा किए जाने वाले सटीक कार्य लॉग।",
        "assigned": "सौंपा गया",
        "completed": "पूरा हुआ",
        "pending": "लंबित",
        "water_risk_extreme": "🚨 रोग प्रसार जोखिम सूचकांक (अत्यधिक)",
        "water_risk_warning": "⚠️ रोग प्रसार जोखिम सूचकांक (चेतावनी)",
        "weather_temp": "तापमान",
        "weather_humidity": "आर्द्रता",
        "weather_cond": "मौसम की स्थिति",
        "weather_city": "शहर",
        "active_model": "सक्रिय मॉडल"
    },
    "mr": {
        "app_title": "क्रॉपगार्ड AI",
        "app_subtitle": "बुद्धिमान पीक रोग ओळख आणि व्यवस्थापन प्रणाली",
        "settings": "⚙️ सेटिंग्स",
        "expert_mode": "तज्ञ मोड",
        "expert_help": "मॉडेलचे नाव, प्रसार परिस्थिती आणि सविस्तर अंदाज दाखवतो.",
        "city_input": "शहर (हवामान)",
        "city_help": "पर्यायी — हवामानावर आधारित रोग वाढीचा धोका दर्शवतो.",
        "city_placeholder": "उदा. पुणे, मुंबई",
        "sys_status": "सिस्टमची स्थिती",
        "model": "मॉडेल",
        "classes": "वर्ग (Classes)",
        "kb_entries": "ज्ञानकोश (Knowledge Base)",
        "weather_api": "हवामान API",
        "user_rating": "वापरकर्ता समाधान",
        "features": "✨ प्लँटिक्स आणि ॲग्रियो फीचर्स",
        "photo_quality": "फोटो गुणवत्ता तपासणी",
        "treatment_plan": "७-दिवसीय उपचार योजना",
        "urgency_score": "तातडीचा स्कोर",
        "cost_estimator": "खर्च कॅल्क्युलेटर",
        "json_export": "JSON रिपोर्ट निर्यात",
        "ndvi_feed": "NDVI सॅटेलाइट फीड",
        "scouting_log": "वर्कग्रुप स्काउटिंग लॉग",
        "quick_crop_guide": "त्वरित पीक मार्गदर्शक (पर्यायी)",
        "quick_crop_help": "स्कॅन करण्यापूर्वी फोटोग्राफी टिप्स दर्शवतो.",
        "general": "— सामान्य —",
        "upload_leaf": "📷 पानावरील रोगाचा फोटो अपलोड करा",
        "upload_help": "समर्थित स्वरूप: JPG, PNG · कमाल १२ MB",
        "drag_drop": "ड्रॅग आणि ड्रॉप करा किंवा अपलोड करण्यासाठी क्लिक करा",
        "upload_instructions": "बाधित पानाचा स्पष्ट, चांगल्या प्रकाशातील क्लोज-अप फोटो वापरा.",
        "analyzing": "पानाच्या प्रतिमेचे विश्लेषण सुरू आहे…",
        "analyze_btn": "🔍 रोगाचे विश्लेषण करा",
        "results_appear": "विश्लेषणानंतर निकाल येथे दिसतील",
        "upload_first": "फोटो अपलोड करा → गुणवत्ता तपासा → विश्लेषण करा",
        "low_quality_warn": "फोटोची कमी गुणवत्ता — तुम्ही तरीही विश्लेषण करू शकता, पण अचूकता कमी होऊ शकते.",
        "photo_poor_warn": "विश्वसनीय निदानासाठी फोटो खूप खराब असू शकतो — पुन्हा फोटो घेण्याचा विचार करा.",
        "fetching_weather": "हवामानाची माहिती गोळा करत आहे…",
        "weather_disabled": "हवामान सेवा बंद आहे. Secrets मध्ये OPENWEATHER_API_KEY जोडा.",
        "weather_failed": "हवामानाची माहिती मिळाली नाही — शहराचे नाव तपासा.",
        "very_low_conf": "खूप कमी आत्मविश्वास. एक स्पष्ट आणि जवळचा फोटो घ्या.",
        "low_conf": "कमी आत्मविश्वास. चांगल्या प्रकाशात पुन्हा फोटो घेण्याचा विचार करा.",
        "mod_conf": "मध्यम आत्मविश्वास. उपचारापूर्वी खालील लक्षणांची पडताळणी करा.",
        "save_history_fail": "इतिहासामध्ये जतन करू शकलो नाही: ",
        "action_priority": "कृती प्राधान्य",
        "crop": "पीक",
        "disease": "रोग",
        "cause": "कारण",
        "severity": "तीव्रता",
        "confidence": "विश्वासार्हता",
        "healthy_msg": "तुमचे रोप निरोगी दिसत आहे.",
        "prescriptions": "💊 प्लँटिक्स औषधोपचार",
        "chemical_tab": "🧪 रासायनिक उपचार",
        "organic_tab": "🌿 सेंद्रिय पर्याय",
        "prevention_tab": "🛡️ प्रतिबंधात्मक उपाय",
        "cost_panel_title": "💰 उपचार खर्च अंदाजक (₹)",
        "field_size": "शेत आकारमान",
        "cost_per_cycle": "अंदाजे फवारणी खर्च",
        "cost_note": "प्रति फवारणी चक्र केवळ अंदाज खर्च. प्रत्यक्ष किंमती ब्रँड आणि प्रदेशानुसार बदलू शकतात.",
        "similar_diseases": "🔀 समान / गोंधळात टाकणारे रोग",
        "top_predictions": "📊 शीर्ष ३ अंदाज",
        "expert_class": "मॉडेल वर्ग",
        "feedback_title": "हे निदान उपयुक्त होते का?",
        "fb_yes": "👍 होय",
        "fb_no": "👎 नाही",
        "fb_thanks": "तुमच्या अभिप्रायाबद्दल धन्यवाद!",
        "fb_try_again": "स्पष्ट फोटो वापरून पहा किंवा लायब्ररी टॅबमध्ये समान रोगांची तुलना करा.",
        "export_json_btn": "⬇️ JSON रिपोर्ट निर्यात करा",
        "generate_pdf_btn": "📄 PDF तयार करा",
        "download_pdf_btn": "⬇️ PDF डाउनलोड करा",
        "generating_pdf": "PDF तयार केली जात आहे…",
        "pdf_error": "PDF त्रुटी: ",
        "scan_history_title": "📋 स्कॅनिंगचा इतिहास",
        "no_scans": "अद्याप कोणतेही स्कॅन नाहीत. आधी डिटेक्शन टॅबमध्ये विश्लेषण करा.",
        "export_csv_btn": "⬇️ CSV निर्यात करा",
        "clear_history_btn": "🗑️ इतिहास साफ करा",
        "cleared_scans": "इतिहास साफ केला.",
        "disease_library_title": "📚 रोग लायब्ररी",
        "search_label": "शोधा",
        "search_placeholder": "उदा. टोमॅटो, करपा, कवक…",
        "type_label": "प्रकार",
        "all_types": "सर्व",
        "full_details": "पूर्ण तपशील पहा",
        "no_match": "तुमच्या शोधाशी जुळणारा कोणताही रोग आढळला नाही.",
        "symptoms": "रोगाची लक्षणे",
        "medicines": "औषधे",
        "prevention": "प्रतिबंधात्मक उपाय",
        "do_not": "काय करू नये",
        "compare_title": "⚖️ रोगांची तुलना करा",
        "compare_subtitle": "दोन रोगांची समोरासमोर तुलना करा — जेव्हा लक्षणे सारखी दिसतात तेव्हा फायदेशीर ठरते.",
        "select_diff": "तुलना करण्यासाठी दोन भिन्न रोग निवडा.",
        "quick_diff": "🔍 त्वरित फरक",
        "same_crop_warn": "तुलनेसाठी दोन भिन्न रोग निवडा.",
        "about_title": "ℹ️ क्रॉपगार्ड AI बद्दल",
        "ndvi_title": "🛰️ NDVI वनस्पती आरोग्य नकाशा (ॲग्रियो शैली)",
        "ndvi_subtitle": "शेताच्या भागांचे अचूक ड्रोन आणि उपग्रह इमेजरीद्वारे विश्लेषण.",
        "plot_status": "प्लॉटची सद्यस्थिती",
        "scouting_title": "📋 वर्कग्रुप स्काउटिंग आणि ऑपरेशन्स लॉग",
        "scouting_subtitle": "कृषी सल्लागार आणि ऑपरेटर यांच्यामध्ये सामायिक केलेले अचूक कार्य लॉग.",
        "assigned": "नेमून दिलेले",
        "completed": "पूर्ण झाले",
        "pending": "प्रलंबित",
        "water_risk_extreme": "🚨 रोग प्रसार वाढ धोका निर्देशांक (अति-धोका)",
        "water_risk_warning": "⚠️ रोग प्रसार वाढ धोका निर्देशांक (इशारा)",
        "weather_temp": "तापमान",
        "weather_humidity": "आर्द्रता",
        "weather_cond": "हवामान स्थिती",
        "weather_city": "शहर",
        "active_model": "सक्रिय मॉडेल"
    }
}

# Translate simple labels
def t(key: str, lang: str = "en") -> str:
    """Helper function to fetch localized strings."""
    return UI_TRANSLATIONS.get(lang, UI_TRANSLATIONS["en"]).get(key, UI_TRANSLATIONS["en"].get(key, key))

# Regional mappings for Crop Names
CROP_TRANSLATIONS: dict[str, dict[str, str]] = {
    "Apple": {"hi": "सेब", "mr": "सफरचंद"},
    "Blueberry": {"hi": "ब्लूबेरी", "mr": "ब्लूबेरी"},
    "Cherry": {"hi": "चेरी", "mr": "चेरी"},
    "Corn (maize)": {"hi": "मक्का (कॉर्न)", "mr": "मका"},
    "Corn / Maize": {"hi": "मक्का (कॉर्न)", "mr": "मका"},
    "Grape": {"hi": "अंगूर", "mr": "द्राक्ष"},
    "Orange": {"hi": "संतरा (साइट्रस)", "mr": "संत्रा"},
    "Peach": {"hi": "आड़ू (पीच)", "mr": "पीच"},
    "Pepper, bell": {"hi": "शिमला मिर्च", "mr": "ढोबळी मिरची"},
    "Bell Pepper": {"hi": "शिमला मिर्च", "mr": "ढोबळी मिरची"},
    "Potato": {"hi": "आलू", "mr": "बटाटा"},
    "Raspberry": {"hi": "रास्पबेरी", "mr": "रास्पबेरी"},
    "Soybean": {"hi": "सोयाबीन", "mr": "सोयाबीन"},
    "Squash": {"hi": "कद्दू / स्क्वैश", "mr": "लाल भोपळा"},
    "Strawberry": {"hi": "स्ट्रॉबेरी", "mr": "स्ट्रॉबेरी"},
    "Tomato": {"hi": "टमाटर", "mr": "टोमॅटो"},
    "General": {"hi": "सामान्य", "mr": "सामान्य"}
}

# Regional disease names dictionary to offer beautiful translations
DISEASE_NAME_TRANSLATIONS: dict[str, dict[str, str]] = {
    "Apple Scab": {"hi": "सेब का पपड़ी रोग (Scab)", "mr": "सफरचंदावरील खरुज रोग (Scab)"},
    "Apple Black Rot": {"hi": "सेब का काला सड़न रोग (Black Rot)", "mr": "सफरचंदावरील काळी सड (Black Rot)"},
    "Cedar Apple Rust": {"hi": "देवदार सेब का गेरूआ रोग (Rust)", "mr": "सफरचंदावरील तांबेरा रोग (Rust)"},
    "Healthy Apple": {"hi": "स्वस्थ सेब", "mr": "निरोगी सफरचंद"},
    "Healthy Blueberry": {"hi": "स्वस्थ ब्लूबेरी", "mr": "निरोगी ब्लूबेरी"},
    "Cherry Powdery Mildew": {"hi": "चेरी का चूर्णिल आसिता रोग (Powdery Mildew)", "mr": "चेरीवरील भुरी रोग (Powdery Mildew)"},
    "Healthy Cherry": {"hi": "स्वस्थ चेरी", "mr": "निरोगी चेरी"},
    "Gray Leaf Spot": {"hi": "धूसर पत्ती धब्बा रोग (Gray Leaf Spot)", "mr": "पानावरील करड्या रंगाचे डाग (Gray Leaf Spot)"},
    "Common Corn Rust": {"hi": "मक्के का सामान्य गेरूआ रोग (Common Rust)", "mr": "मक्यावरील तांबेरा रोग (Common Rust)"},
    "Northern Corn Leaf Blight": {"hi": "मक्के का उत्तरी पत्ती झुलसा रोग (Northern Leaf Blight)", "mr": "मक्यावरील पानावरील करपा रोग (Northern Leaf Blight)"},
    "Healthy Corn": {"hi": "स्वस्थ मक्का", "mr": "निरोगी मका"},
    "Grape Black Rot": {"hi": "अंगूर का काला सड़न रोग (Black Rot)", "mr": "द्राक्षावरील काळी सड (Black Rot)"},
    "Esca / Black Measles": {"hi": "एस्का / ब्लैक मीजल्स रोग", "mr": "द्राक्षावरील एस्का (काळे गोवर) रोग"},
    "Grape Leaf Blight": {"hi": "अंगूर का पत्ती झुलसा रोग (Leaf Blight)", "mr": "द्राक्षावरील पानावरील करपा रोग (Leaf Blight)"},
    "Healthy Grape": {"hi": "स्वस्थ अंगूर", "mr": "निरोगी द्राक्ष"},
    "Citrus Greening / HLB": {"hi": "संतरे का सिट्रस ग्रीनिंग रोग (HLB)", "mr": "संत्र्यावरील सिट्रस ग्रीनिंग रोग (HLB)"},
    "Peach Bacterial Spot": {"hi": "आड़ू का जीवाणु धब्बा रोग (Bacterial Spot)", "mr": "पीचवरील जीवाणूजन्य डाग (Bacterial Spot)"},
    "Healthy Peach": {"hi": "स्वस्थ आड़ू", "mr": "निरोगी पीच"},
    "Pepper Bacterial Spot": {"hi": "शिमला मिर्च का जीवाणु धब्बा रोग", "mr": "ढोबळी मिरचीवरील जीवाणूजन्य डाग (Bacterial Spot)"},
    "Healthy Bell Pepper": {"hi": "स्वस्थ शिमला मिर्च", "mr": "निरोगी ढोबळी मिरची"},
    "Potato Early Blight": {"hi": "आलू का अगेती झुलसा रोग (Early Blight)", "mr": "बटाट्यावरील लवकर येणारा करपा (Early Blight)"},
    "Potato Late Blight": {"hi": "आलू का पछेती झुलसा रोग (Late Blight)", "mr": "बटाट्यावरील उशिरा येणारा करपा (Late Blight)"},
    "Healthy Potato": {"hi": "स्वस्थ आलू", "mr": "निरोगी बटाटा"},
    "Healthy Raspberry": {"hi": "स्वस्थ रास्पबेरी", "mr": "निरोगी रास्पबेरी"},
    "Healthy Soybean": {"hi": "स्वस्थ सोयाबीन", "mr": "निरोगी सोयाबीन"},
    "Squash Powdery Mildew": {"hi": "कद्दू का चूर्णिल आसिता रोग (Powdery Mildew)", "mr": "लाल भोपळ्यावरील भुरी रोग (Powdery Mildew)"},
    "Strawberry Leaf Scorch": {"hi": "स्ट्रॉबेरी का पत्ती झुलसा रोग (Leaf Scorch)", "mr": "स्ट्रॉबेरीवरील पानावरील करपा रोग (Leaf Scorch)"},
    "Healthy Strawberry": {"hi": "स्वस्थ स्ट्रॉबेरी", "mr": "निरोगी स्ट्रॉबेरी"},
    "Tomato Bacterial Spot": {"hi": "टमाटर का जीवाणु धब्बा रोग", "mr": "टोमॅटोवरील जीवाणूजन्य डाग (Bacterial Spot)"},
    "Tomato Early Blight": {"hi": "टमाटर का अगेती झुलसा रोग (Early Blight)", "mr": "टोमॅटोवरील लवकर येणारा करपा (Early Blight)"},
    "Tomato Late Blight": {"hi": "टमाटर का पछेती झुलसा रोग (Late Blight)", "mr": "टोमॅटोवरील उशिरा येणारा करपा (Late Blight)"},
    "Tomato Leaf Mold": {"hi": "टमाटर का पत्ती मोल्ड रोग (Leaf Mold)", "mr": "टोमॅटोवरील पानावरील बुरशी रोग (Leaf Mold)"},
    "Tomato Septoria Leaf Spot": {"hi": "टमाटर का सेप्टोरिया पत्ती धब्बा रोग", "mr": "टोमॅटोवरील सेप्टोरिया पानावरील डाग रोग"},
    "Tomato Spider Mites": {"hi": "टमाटर का मकड़ी माइट्स कीट प्रकोप", "mr": "टोमॅटोवरील लाल कोळी किडींचा प्रादुर्भाव"},
    "Tomato Target Spot": {"hi": "टमाटर का टार्गेट स्पॉट रोग", "mr": "टोमॅटोवरील गोलाकार टार्गेट डाग रोग"},
    "Tomato Yellow Leaf Curl Virus": {"hi": "टमाटर का पीला पत्ती कर्ल वायरस (Yellow Leaf Curl)", "mr": "टोमॅटोवरील पिवळा पानांचा चुरडा-मुरडा व्हायरस"},
    "Tomato Mosaic Virus": {"hi": "टमाटर का मोज़ेक वायरस रोग", "mr": "टोमॅटोवरील मोझॅक व्हायरस रोग"},
    "Healthy Tomato": {"hi": "स्वस्थ टमाटर", "mr": "निरोगी टोमॅटो"}
}

# Standard word/field translations to translate descriptions on the fly
TERM_TRANSLATIONS: dict[str, dict[str, str]] = {
    "Fungal": {"hi": "कवक जनित (Fungal)", "mr": "बुरशीजन्य (Fungal)"},
    "Bacterial": {"hi": "जीवाणु जनित (Bacterial)", "mr": "जीवाणूजन्य (Bacterial)"},
    "Viral": {"hi": "विषाणु जनित (Viral)", "mr": "विषाणूजन्य (Viral)"},
    "Pest": {"hi": "कीट प्रकोप (Pest)", "mr": "किडींचा प्रादुर्भाव (Pest)"},
    "Healthy": {"hi": "स्वस्थ (Healthy)", "mr": "निरोगी (Healthy)"},
    "Low": {"hi": "कम", "mr": "कमी"},
    "Medium": {"hi": "सामान्य", "mr": "मध्यम"},
    "High": {"hi": "अत्यधिक", "mr": "जास्त"},
    "Critical": {"hi": "गंभीर", "mr": "गंभीर"},
    "None": {"hi": "कोई नहीं", "mr": "काही नाही"},
    "Chemical": {"hi": "रासायनिक", "mr": "रासायनिक"},
    "Organic": {"hi": "जैविक", "mr": "सेंद्रिय"}
}

def translate_crop(crop_name: str, lang: str = "en") -> str:
    if lang == "en":
        return crop_name
    return CROP_TRANSLATIONS.get(crop_name, {}).get(lang, crop_name)

def translate_disease_name(disease_name: str, lang: str = "en") -> str:
    if lang == "en":
        return disease_name
    
    # Try direct mapping
    for eng, trans in DISEASE_NAME_TRANSLATIONS.items():
        if eng.lower() in disease_name.lower() or disease_name.lower() in eng.lower():
            return trans.get(lang, disease_name)
    return disease_name

def translate_term(term: str, lang: str = "en") -> str:
    if lang == "en":
        return term
    return TERM_TRANSLATIONS.get(term, {}).get(lang, term)

def translate_disease_info(info: dict[str, Any], lang: str = "en") -> dict[str, Any]:
    """Dynamically translates knowledge base dictionary parameters to target language."""
    if lang == "en" or not info:
        return info

    translated = info.copy()
    translated["raw_type"] = info.get("type", "Unknown") # Keep raw English type for filtering

    # Translate top-level fields
    translated["common_name"] = translate_disease_name(info.get("common_name", ""), lang)
    translated["crop"] = translate_crop(info.get("crop", ""), lang)
    translated["type"] = translate_term(info.get("type", ""), lang)
    translated["severity"] = translate_term(info.get("severity", ""), lang)

    # Let's provide regional equivalents for Cause
    cause = info.get("cause", "")
    if "Fungal" in cause:
        cause = cause.replace("Fungal", translate_term("Fungal", lang))
    if "Bacterial" in cause:
        cause = cause.replace("Bacterial", translate_term("Bacterial", lang))
    if "Viral" in cause:
        cause = cause.replace("Viral", translate_term("Viral", lang))
    translated["cause"] = cause

    # Symptoms translations
    # In a real environment, we'd have a full list. We will provide localized lists for common diseases
    # or fallback to direct translations of standard diagnostic terms.
    # To keep it extremely high fidelity without complex translation APIs:
    symptoms = info.get("symptoms", [])
    translated_symptoms = []
    for s in symptoms:
        translated_symptoms.append(_translate_sentence(s, lang))
    translated["symptoms"] = translated_symptoms

    # Do not list
    do_nots = info.get("do_not", [])
    translated_do_nots = []
    for d in do_nots:
        translated_do_nots.append(_translate_sentence(d, lang))
    translated["do_not"] = translated_do_nots

    # Organic alternatives
    orgs = info.get("organic_alternatives", [])
    translated_orgs = []
    for o in orgs:
        translated_orgs.append(_translate_sentence(o, lang))
    translated["organic_alternatives"] = translated_orgs

    # Prevention steps
    prevs = info.get("prevention", [])
    translated_prevs = []
    for p in prevs:
        translated_prevs.append(_translate_sentence(p, lang))
    translated["prevention"] = translated_prevs

    # Medicines list
    meds = info.get("medicines", [])
    translated_meds = []
    for m in meds:
        m_trans = m.copy()
        m_trans["name"] = _translate_sentence(m.get("name", ""), lang)
        m_trans["dose"] = _translate_sentence(m.get("dose", ""), lang)
        m_trans["frequency"] = _translate_sentence(m.get("frequency", ""), lang)
        translated_meds.append(m_trans)
    translated["medicines"] = translated_meds

    # Best spray time and spread conditions
    if info.get("best_spray_time"):
        translated["best_spray_time"] = _translate_sentence(info["best_spray_time"], lang)
    if info.get("spread_conditions"):
        translated["spread_conditions"] = _translate_sentence(info["spread_conditions"], lang)

    return translated


@st.cache_data(show_spinner=False)
def get_translated_kb(_kb: dict[str, Any], lang: str) -> dict[str, Any]:
    """Caches the translated version of the knowledge base to prevent expensive loop translations on every rerun."""
    if lang == "en" or not _kb:
        return _kb
    return {key: translate_disease_info(value, lang) for key, value in _kb.items()}

# Internal translator for key phrases in descriptions
COMMON_PHRASE_TRANSLATIONS: dict[str, dict[str, str]] = {
    # General Remedies
    "Neem oil spray (5ml per litre)": {
        "hi": "नीम का तेल छिड़काव (5 मिली प्रति लीटर)",
        "mr": "कडुनिंबाच्या तेलाची फवारणी (५ मिली प्रति लिटर)"
    },
    "Bordeaux mixture (1%)": {
        "hi": "बोर्डो मिश्रण (1%)",
        "mr": "बोर्डो मिश्रण फवारणी (१%)"
    },
    "Avoid overhead irrigation": {
        "hi": "ऊपर से सिंचाई (ओवरहेड सिंचाई) करने से बचें",
        "mr": "तुषार किंवा पानावरील सिंचन पद्धत टाळा"
    },
    "Prune trees to improve air circulation": {
        "hi": "हवा के प्रवाह को बेहतर बनाने के लिए छंटाई करें",
        "mr": "हवेचा प्रवाह वाढवण्यासाठी फांद्यांची छाटणी करा"
    },
    "Do not overhead irrigate": {
        "hi": "पत्तियों के ऊपर पानी डालने से बचें",
        "mr": "पानांवर पाणी टाळणे टाळा"
    },
    "Early morning or evening": {
        "hi": "सुबह जल्दी या शाम को",
        "mr": "सकाळी लवकर किंवा संध्याकाळी"
    },
    "Early morning": {
        "hi": "सुबह जल्दी",
        "mr": "सकाळी लवकर"
    },
    "Every 10 days": {
        "hi": "हर 10 दिन में",
        "mr": "दर १० दिवसांनी"
    },
    "Every 7-10 days": {
        "hi": "हर 7-10 दिन में",
        "mr": "दर ७ ते १० दिवसांनी"
    },
    "Every 14 days": {
        "hi": "हर 14 दिन में",
        "mr": "दर १४ दिवसांनी"
    },
    "2.5g per litre": {
        "hi": "2.5 ग्राम प्रति लीटर",
        "mr": "२.५ ग्रॅम प्रति लिटर"
    },
    "2g per litre": {
        "hi": "2 ग्राम प्रति लीटर",
        "mr": "२ ग्रॅम प्रति लिटर"
    },
    "1ml per litre": {
        "hi": "1 मिली प्रति लीटर",
        "mr": "१ मिली प्रति लिटर"
    },
    "3g per litre": {
        "hi": "3 ग्राम प्रति लीटर",
        "mr": "३ ग्रॅम प्रति लिटर"
    },
    "Remove infected plant debris after harvest": {
        "hi": "कटाई के बाद संक्रमित पौधों के अवशेषों को हटा दें और नष्ट करें",
        "mr": "काढणीनंतर शेतातील बाधित झाडांचे अवशेष गोळा करून नष्ट करा"
    },
    "Maintain proper plant spacing": {
        "hi": "पौधों के बीच उचित दूरी बनाए रखें",
        "mr": "झाडांमध्ये योग्य अंतर राखा"
    },
    "Use certified disease-free seed tubers": {
        "hi": "प्रमाणित रोगमुक्त आलू कंदों का उपयोग करें",
        "mr": "प्रमाणित रोगमुक्त बेणे/बटाट्यांचे कंद वापरा"
    },
    "Crop rotation every season": {
        "hi": "हर सीजन में फसल चक्र (Crop Rotation) अपनाएं",
        "mr": "दर हंगामात पिकांची फेरपालट करा"
    },
    "Do not spray during rain": {
        "hi": "बारिश के दौरान छिड़काव न करें",
        "mr": "पावसात फवारणी करू नका"
    },
    "Do not overwater": {
        "hi": "अत्यधिक पानी न दें",
        "mr": "गरजेपेक्षा जास्त पाणी देऊ नका"
    },
    "Plant resistant varieties": {
        "hi": "रोग-प्रतिरोधी किस्में लगाएं",
        "mr": "रोग-प्रतिकारक्षम वाणांची लागवड करा"
    },
    "Hill up soil around plants": {
        "hi": "पौधों के चारों ओर मिट्टी चढ़ाएं (अर्थिंग अप)",
        "mr": "झाडांच्या मुळाशी मातीची भर द्या (वरंबा करा)"
    },
    "Destroy volunteer potato plants": {
        "hi": "जंगली या अवांछित आलू के पौधों को नष्ट करें",
        "mr": "शेतातील अवांछित बटाट्यांची रोपे नष्ट करा"
    },
    "Monitor daily during cool wet weather": {
        "hi": "ठंडे और गीले मौसम के दौरान रोजाना निगरानी करें",
        "mr": "थंड आणि ओलसर हवामानात दररोज पिकाचे निरीक्षण करा"
    },
    "Do not delay treatment — disease spreads within 24 hours": {
        "hi": "उपचार में देरी न करें — बीमारी 24 घंटे के भीतर फैलती है",
        "mr": "उपचारात उशीर करू नका — रोग २४ तासांत वेगाने पसरतो"
    },
    "Do not compost infected plant material": {
        "hi": "संक्रमित पौधों की पत्तियों को खाद में न डालें",
        "mr": "बाधित झाडांचे अवशेष कंपोस्ट खतासाठी वापरू नका"
    },
    "Do not plant infected tubers": {
        "hi": "संक्रमित आलू कंद न लगाएं",
        "mr": "बाधित बटाट्यांची लागवड करू नका"
    },
    "Copper hydroxide spray (2g per litre)": {
        "hi": "कॉपर हाइड्रोक्साइड छिड़काव (2 ग्राम प्रति लीटर)",
        "mr": "कॉपर हायड्रॉक्साइड फवारणी (२ ग्रॅम प्रति लिटर)"
    },
    "Bordeaux mixture (1%) as protectant": {
        "hi": "सुरक्षात्मक उपाय के रूप में बोर्डो मिश्रण (1%)",
        "mr": "प्रतिबंधात्मक उपाय म्हणून बोर्डो मिश्रण (१%)"
    },
    "Yellow halo around spots": {
        "hi": "धब्बों के चारों ओर पीला घेरा (हलो)",
        "mr": "डागांच्या भोवती पिवळसर कडे (हलो)"
    },
    "Spots appear on older lower leaves first": {
        "hi": "धब्बे सबसे पहले पुरानी निचली पत्तियों पर दिखाई देते हैं",
        "mr": "डाग सर्वात आधी खालील जुन्या पानांवर दिसू लागतात"
    },
    "Leaves turn yellow and drop": {
        "hi": "पत्तियां पीली होकर गिर जाती हैं",
        "mr" : "पाने पिवळी पडतात आणि गळून पडतात"
    },
    "Dark brown circular spots with concentric rings (target-board pattern)": {
        "hi": "संकेंद्रित छल्लों के साथ गहरे भूरे रंग के गोलाकार धब्बे (टारगेट-बोर्ड जैसा पैटर्न)",
        "mr": "वर्तुळाकार रिंग असलेले गडद तपकिरी गोल डाग (टारगेट-बोर्ड सारखा पॅटर्न)"
    },
    "Water-soaked pale green spots on leaves": {
        "hi": "पत्तियों पर पानी से भीगे हुए हल्के हरे रंग के धब्बे",
        "mr": "पानांवर तेलकट आणि फिकट हिरव्या रंगाचे पाण्याचे डाग पडणे"
    },
    "Spots turn dark brown to black rapidly": {
        "hi": "धब्बे तेजी से गहरे भूरे से काले रंग में बदल जाते हैं",
        "mr": "डाग वेगाने गडद तपकिरी किंवा काळे पडतात"
    },
    "White cottony growth on underside of leaves in humid conditions": {
        "hi": "नम परिस्थितियों में पत्तियों के निचले हिस्से पर सफेद रुई जैसी कवक वृद्धि",
        "mr": "दमट हवामानात पानाच्या पाठीमागच्या बाजूला पांढरी कापसासारखी बुरशी वाढते"
    },
    "Infected tubers show reddish-brown rot": {
        "hi": "संक्रमित कंदों में लाल-भूरे रंग की सड़न दिखाई देती है",
        "mr": "बाधित बटाट्यांमध्ये लालसर-तपकिरी रंगाची सड दिसते"
    },
    "Entire field can be destroyed within days": {
        "hi": "कुछ ही दिनों में पूरा खेत नष्ट हो सकता है",
        "mr": "काही दिवसांतच संपूर्ण शेत उद्ध्वस्त होऊ शकते"
    }
}

def _translate_sentence(sentence: str, lang: str) -> str:
    """Translates known sentences/phrases directly, falls back to structural modifications."""
    if lang == "en":
        return sentence

    # Match exact common phrase
    for eng, trans in COMMON_PHRASE_TRANSLATIONS.items():
        if eng.lower() == sentence.strip().lower():
            return trans.get(lang, sentence)
        
    # Partial matching for active ingredients or standard remedies
    s_lower = sentence.lower()
    t_text = sentence

    # Translate standard pesticide names and doses in partial matching
    if lang == "hi":
        if "neem oil" in s_lower:
            t_text = t_text.replace("Neem oil", "नीम का तेल")
        if "bordeaux mixture" in s_lower:
            t_text = t_text.replace("Bordeaux mixture", "बोर्डो मिश्रण")
        if "copper oxychloride" in s_lower:
            t_text = t_text.replace("Copper oxychloride", "कॉपर ऑक्सीक्लोराइड")
        if "mancozeb" in s_lower:
            t_text = t_text.replace("Mancozeb", "मैनकोजेब")
        if "captan" in s_lower:
            t_text = t_text.replace("Captan", "कैप्टान")
        if "sulfur" in s_lower:
            t_text = t_text.replace("Sulfur", "सल्फर (गंधक)")
        if "every 10 days" in s_lower:
            t_text = t_text.replace("every 10 days", "हर 10 दिन में")
        if "every 7 days" in s_lower:
            t_text = t_text.replace("every 7 days", "हर 7 दिन में")
        if "every 14 days" in s_lower:
            t_text = t_text.replace("every 14 days", "हर 14 दिन में")
        if "per litre" in s_lower:
            t_text = t_text.replace("per litre", "प्रति लीटर")
        if "per acre" in s_lower:
            t_text = t_text.replace("per acre", "प्रति एकड़")
    elif lang == "mr":
        if "neem oil" in s_lower:
            t_text = t_text.replace("Neem oil", "कडुनिंब तेल")
        if "bordeaux mixture" in s_lower:
            t_text = t_text.replace("Bordeaux mixture", "बोर्डो मिश्रण")
        if "copper oxychloride" in s_lower:
            t_text = t_text.replace("Copper oxychloride", "कॉपर ऑक्सिक्लोराईड")
        if "mancozeb" in s_lower:
            t_text = t_text.replace("Mancozeb", "मॅन्कोझेब")
        if "captan" in s_lower:
            t_text = t_text.replace("Captan", "कॅप्टन")
        if "sulfur" in s_lower:
            t_text = t_text.replace("Sulfur", "सल्फर (गंधक)")
        if "every 10 days" in s_lower:
            t_text = t_text.replace("every 10 days", "दर १० दिवसांनी")
        if "every 7 days" in s_lower:
            t_text = t_text.replace("every 7 days", "दर ७ दिवसांनी")
        if "every 14 days" in s_lower:
            t_text = t_text.replace("every 14 days", "दर १४ दिवसांनी")
        if "per litre" in s_lower:
            t_text = t_text.replace("per litre", "प्रति लिटर")
        if "per acre" in s_lower:
            t_text = t_text.replace("per acre", "प्रति एकर")

    return t_text
