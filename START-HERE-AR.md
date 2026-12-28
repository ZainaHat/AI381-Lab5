# البداية السريعة – AI381 Lab 6

هذه نسخة مبنية على ملفات Lab 5 المرفقة، وفيها إضافات Lab 6. افتحي المجلد في VS Code.
للتفصيل افتحي LAB6-QUICKSTART.md وفيه كل أوامر التشغيل والنشر والفيديو.

## أول خطوة – داخل Terminal (PowerShell)

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt -r requirements-lab6.txt
.\.venv\Scripts\python.exe -m src.train.train
.\.venv\Scripts\python.exe -m pytest -q
```

- ثم اتبعي الجزء 1 في LAB6-QUICKSTART.md لتشغيل vLLM، أو استخدمي Ollama كبديل إذا تعذر vLLM.
- لا تغلقي نوافذ السيرفرات أثناء التجربة، وافتحي Terminal جديد لكل أمر تشغيل.
- واجهة المودل التقليدي: http://localhost:8000/docs
- واجهة الـ Agent: http://localhost:8002/docs
- تتبع MLflow: http://localhost:5000
- مراقبة Grafana: http://localhost:3000

## ماذا أضيف؟
- llm/agent.py: خدمة RAG تستخدم مودل Churn من Lab 5 عبر /predict.
- llm/docs: وثائق عربية وإنجليزية لاسترجاع المعلومات.
- llm/golden.json: 24 حالة تقييم، ست منها أسئلة باللغة العربية.
- llm/benchmark.py: قياس TTFT وTokens/s عند Concurrency 1 و4.
- llm/evaluate.py: Exact Match وLLM-as-judge مع بوابة نجاح وفشل.
- llm/guardrails.py: منع PII والإدخال الطويل وحقن التعليمات.
- .github/workflows/lab6-deploy.yml: بناء صورة CPU وإعداد نشر Azure باستخدام OIDC.
- .github/workflows/lab6-evaluate.yml: الاختبار والتقييم الحقيقي عبر نموذج محلي.
- COST.md: معادلة تكلفة مليون توكن، وllm/cost.py يحسبها من القياسات الفعلية.
- monitoring/dashboard.json: إضافة مقاييس التوكن وزمن الاستجابة للوحة Lab 5.

## ما تحقق في بيئة الإعداد؟
- نجح تدريب النموذج التقليدي: ROC AUC = 0.783، F1 = 0.512.
- نجحت 16 من 16 اختبار Python (اختبارات LLM تستخدم ردًا وهميًا لغاية الاختبار فقط).
- تأكدنا من الاتصال بخدمة Lab 5 الحقيقية: احتمال الانسحاب للحالة التجريبية = 0.866.
- لا توجد نتائج Benchmark حقيقية أو رابط Azure جاهز أو تقييم LLM حقيقي حتى تشغيلها على جهازك.

راجعي الكود وافهميه وعدليه بما يتوافق مع شغلك ومتطلبات الدكتور؛ اشرحي النتائج الحقيقية في الفيديو بصوتك ووجهك.
