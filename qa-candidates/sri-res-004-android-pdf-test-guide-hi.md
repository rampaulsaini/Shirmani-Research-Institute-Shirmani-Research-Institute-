# SRI-RES-004 — Android और PDF परीक्षण: सरल हिंदी मार्गदर्शिका

**स्थिति:** उपयोगकर्ता/मानव परीक्षक के लिए निर्देश। यह परीक्षण-परिणाम नहीं है।  
**ठीक उसी candidate का परीक्षण करें:**  
- Branch: `qa/sri-res-004-evidence-studio-v2`
- File: `qa-candidates/sri-res-004-evidence-first-research-deliverable-studio-v2.html`
- Expected Git blob SHA: `62d96bcac9aa5e075a4fa2ca1bf6caa0d2d172f3` (यह वर्तमान Git blob SHA है; डाउनलोड की गई HTML का SHA-256 नहीं।)

## 1. फोन पर परीक्षण कैसे शुरू करें

1. Android फोन में Chrome खोलें।
2. ऊपर दिए गए QA candidate की GitHub फ़ाइल खोलें:  
   https://github.com/rampaulsaini/Shirmani-Research-Institute-Shirmani-Research-Institute-/blob/qa/sri-res-004-evidence-studio-v2/qa-candidates/sri-res-004-evidence-first-research-deliverable-studio-v2.html
3. GitHub पर **Raw** चुनें। यदि फ़ाइल डाउनलोड हो जाए, तो डाउनलोड की गई HTML फ़ाइल को Chrome में खोलें। केवल इसी QA फ़ाइल का उपयोग करें; मुख्य वेबसाइट/production पर कुछ न बदलें। फ़ाइल का Git blob SHA ऊपर दिए गए वर्तमान SHA से मेल खाना चाहिए।
4. कोई वास्तविक ग्राहक, निजी या गोपनीय जानकारी न डालें। नीचे दिया गया नकली परीक्षण-पाठ इस्तेमाल करें।

## 2. नकली परीक्षण-पाठ

- Topic: भारत में नवीकरणीय ऊर्जा — नमूना परीक्षण
- Research question: FY 2024–25 में स्थापित क्षमता और बिजली उत्पादन में क्या अंतर है?
- Audience: Internal QA
- Source entry: Test report | https://example.org/test.pdf | 2026-12-20 | Sample claim only | Synthetic test; not a real source
- Source quotation/paraphrase: SRC-001 — यह केवल परीक्षण हेतु नकली वाक्य है।
- Interpretation: यह परीक्षण-पाठ है, वास्तविक शोध निष्कर्ष नहीं।
- Uncertainty: स्रोत खोला या सत्यापित नहीं गया।

**ध्यान दें:** example.org का लिंक नकली परीक्षण डेटा है। उसे वास्तविक प्रमाण न मानें।

## 3. Android परीक्षण

1. पेज खुलने और स्क्रीन पर सभी छह अनुभाग दिखने की पुष्टि करें।
2. Portrait स्थिति में देखें कि दाएँ-बाएँ खिसकाना तो नहीं पड़ता।
3. Landscape में घुमाएँ और वापस Portrait करें; भरा हुआ पाठ बना रहना चाहिए।
4. हिंदी मात्रा, संयुक्ताक्षर और अंग्रेज़ी अक्षर लिखें।
5. Topic खाली रखकर Build दबाएँ; स्पष्ट त्रुटि दिखनी चाहिए।
6. Topic भरें, Research question खाली रखें; दूसरी आवश्यक फ़ील्ड की त्रुटि दिखनी चाहिए।
7. दोनों आवश्यक फ़ील्ड भरकर Build दबाएँ; Draft और NOT VERIFIED चेतावनी बनी रहनी चाहिए।
8. Source ledger में एक पाँच-फ़ील्ड पंक्ति और एक अधूरी पंक्ति डालें; पहली NOT CHECKED और दूसरी INCOMPLETE ENTRY होनी चाहिए।
9. `< > & " '` और script-जैसा साधारण पाठ डालें; वह केवल अक्षरों के रूप में दिखे, कोई script न चले।
10. Draft बनने के बाद किसी फ़ील्ड को बदलें और TXT/JSON export करें; नया पाठ होना चाहिए, पुराना नहीं।
11. TXT और JSON डाउनलोड करें; JSON फ़ाइल खुलनी और parse होनी चाहिए।
12. Clipboard अनुमति बंद/अनुपलब्ध हो तो Copy पर ईमानदार manual-copy संदेश आना चाहिए।
13. Tab/keyboard और Android accessibility controls से फ़ील्ड/बटन उपयोग करके देखें।
14. यदि browser में network activity देखना संभव हो, जाँचें कि टूल स्वयं कोई बाहरी request शुरू तो नहीं करता।

## 4. PDF परीक्षण

1. ऊपर का नकली हिंदी-अंग्रेज़ी पाठ भरकर Draft बनाएँ।
2. Print / Save PDF चुनें।
3. प्रिंट/PDF में केवल परिचय/ईमानदार सीमा-नोट, Draft Output और Human Release Checklist अपेक्षित हैं। Research brief, source ledger और analysis वाले input sections प्रिंट में जानबूझकर छिपाए गए हैं।
4. PDF में पहला, बीच का और आखिरी पृष्ठ खोलें।
5. जाँचें कि हिंदी मात्रा, headings, source IDs और लंबा पाठ कटे नहीं।
6. PDF में blank form/input labels नहीं होने चाहिए।
7. PDF को दूसरे viewer में खोलें; text पढ़ने योग्य और चुनने योग्य हो।
8. एक फ़ील्ड बदलें, दोबारा Build और PDF करें; नया PDF नवीनतम पाठ दिखाए।

## 5. परिणाम मुझे कैसे भेजें

हर परीक्षण के सामने इनमें से एक लिखें: **PASS**, **FAIL**, या **NOT TESTED**। FAIL पर स्क्रीनशॉट और क्या दबाया/क्या दिखा, यह लिखें। PDF का परीक्षण हुआ हो तो PDF फ़ाइल भी इस चैट में संलग्न करें। कोई भी परीक्षण न कर पाने पर NOT TESTED लिखें — PASS नहीं।

| परीक्षण समूह | परिणाम |
|---|---|
| Android AND-01 से AND-14 | NOT TESTED |
| PDF PDF-01 से PDF-10 | NOT TESTED |
| फोन मॉडल / Android / Chrome संस्करण | भरना बाकी |
| परीक्षक और तारीख | भरना बाकी |

**रिलीज़ नियम:** Android, PDF, स्वतंत्र स्रोत-समीक्षा, अधिकार-जाँच और ग्राहक-डिलीवरी शर्तें पूरी होने से पहले इसे READY FOR SALE, VERIFIED या ग्राहक को अंतिम deliverable न कहें।
