"""Editable rules for the IT-only project filter. Matching ignores case and punctuation.

Optional environment variables add extra entries (comma-separated):
IT_FILTER_EXTRA_ALLOWED_CATEGORIES, IT_FILTER_EXTRA_DENIED_CATEGORIES,
IT_FILTER_EXTRA_ALLOWED_SKILLS, IT_FILTER_EXTRA_DENIED_SKILLS,
IT_FILTER_EXTRA_ALLOWED_KEYWORDS, IT_FILTER_EXTRA_DENIED_KEYWORDS.
Edit the lists below to remove default entries.
"""


def _words(text: str) -> tuple[str, ...]:
    return tuple(part.strip() for part in text.replace("\n", ",").split(",") if part.strip())


# IT categories (first slug in /projects/<category>/<project>/details).
# The same technologies are also recognized as project skill tags.
ALLOWED_CATEGORIES = _words("""
software-development, software-engineering, software-architecture, software-testing,
custom-software-development, full-stack-development, frontend-development, front-end-development,
backend-development, back-end-development, web-development, website-development, web-design,
website-design, web-programming, html, html5, css, javascript, typescript, php, python, java,
ruby, ruby-on-rails, c-programming, cplusplus-programming, c++-programming, csharp-programming,
c#-programming, c-programming-language, cpp, golang, go-programming, rust, rust-programming,
swift, kotlin, dart, scala, perl, r-programming, matlab, matlab-and-mathematica, cobol,
programming, programming-scripting, scripting, shell-script, shell-scripting, bash, powershell,
automation, ai-automation, workflow-automation, zapier, n8n, make, scraping, web-scraping,
data-scraping, data-extraction, data-processing, data-analysis, data-analytics, data-science,
data-engineering, data-visualization, data-mining, database, databases, database-administration,
database-management, database-development, sql, mysql, postgresql, postgres, mongodb, sqlite,
redis, oracle, microsoft-sql-server, firebase, supabase, big-data, power-bi, tableau,
django, flask, fastapi, laravel, codeigniter, symfony, react, react-js, reactjs, next-js, nextjs,
vue, vue-js, vuejs, angular, angularjs, node-js, nodejs, express-js, nest-js, spring-boot,
dot-net, .net, asp-net, asp-net-core, wordpress, woocommerce, shopify, magento, prestashop,
drupal, joomla, webflow, electron, qt, java-swing, desktop-application, desktop-application-development,
browser-extension, chrome-extension, chrome-extensions, api, api-development, api-developmet,
api-integration, rest-api, graphql, webhooks, webhook, facebook-api, saas, saas-development,
microservices, mobile-app-development, android, android-app-development, android-development,
ios, ios-development, iphone, flutter, react-native, xamarin, ionic, mobile-app-testing,
artificial-intelligence, ai, ai-integration, ai-development, ai-chatbot-development, ai-chatbots,
chatbots, chatbot-development, chatbot, machine-learning, machine-learning-ml, deep-learning,
natural-language-processing, nlp, computer-vision, tensorflow, pytorch, openai, llm,
generative-ai, neural-networks, ai-hw-sw, game-ai-programming, robotics,
devops, cloud-computing, cloud, aws, amazon-web-services, aws-lambda, azure, google-cloud-platform,
google-cloud, docker, kubernetes, terraform, linux, ubuntu, windows-server, unix,
system-admin, system-administration, sysadmin, server-administration, continuous-integration,
ci-cd, github, git, nginx, infrastructure-architecture, cloud-security, active-directory,
network-administration, network-engineer, network-engineering, networking, network-security,
computer-security, cybersecurity, cyber-security, information-security, internet-security,
web-security, application-security, penetration-testing, ethical-hacking, malware-removal,
digital-forensics, cryptography, osint, vulnerability-assessment, security-auditing,
technical-support, it-support, computer-help, it-infrastructure, technology-consulting,
testing-qa, testing, test-automation, web-testing, selenium, quality-assurance,
algorithm, algorithms, embedded-software, embedded-systems, firmware, arduino, raspberry-pi,
microcontroller, microcontroller-programming, iot, internet-of-things, plc, plc-scada,
game-development, unity, unity-3d, unreal-engine, blockchain-development, smart-contracts,
solidity, smart-contract-development, software-architecture-design, coding,
vba, visual-basic, visual-basic-for-applications, excel-vba, google-apps-script,
google-apps-scripting, salesforce-development, erp-development, telegram-bot,
bot-development, automation-scripting, labview, git-github, html5-css,
ui-user-interface, user-interface-ia, crm-development, web-services, web-hosting,
incident-response, reverse-engineering, signal-processing, object-oriented-programming,
""")

DENIED_CATEGORIES = _words("""
business-management, business-development, business-consulting, management-consulting,
business-strategy, business-plans, business-planning, strategic-planning, project-management,
compliance, legal, legal-advice, legal-consulting, legal-research, legal-translation,
intellectual-property-law, contracts, contract-management, copyright, immigration,
accounting, bookkeeping, tax, taxes, tax-compliance, tax-preparation, payroll, finance,
financial-consulting, financial-analysis, financial-research, financial-modeling,
account-management, account-receivables-management, accounts-payable, invoicing,
data-entry, data-collection, data-annotation, copy-typing, typing, transcription,
administrative-support, administration, administrative, virtual-assistant, executive-assistant,
personal-assistant, secretarial, customer-service, customer-support, telemarketing,
article-writing, content-writing, content-creation, content-marketing, copy-editing,
copywriting, creative-writing, ghostwriting, ghost-writing, blog, blogging, proofreading,
writing, editing, technical-writing, research-writing, proposal-bid-writing,
ai-content-creation, ai-content-writing, social-media-management, social-media-marketing,
social-media, influencer-marketing, ugc, user-generated-content, video-production,
video-editing, video-services, filmmaking, photography, product-photography, graphic-design,
logo-design, illustration, adobe-illustrator, animation, 2d-animation, audio-editing,
audio-services, voice-talent, voice-over, voiceover, music, translation,
sales, sales-management, field-sales, marketing, digital-marketing, internet-marketing,
b2b-marketing, email-marketing, affiliate-marketing, lead-generation, public-relations,
recruitment, recruiting, human-resources, talent-acquisition, market-research, research,
sourcing, supplier-sourcing, procurement, delivery, logistics, packing-shipping,
event-management, tutoring, teaching-lecturing, language-tutoring, math-tutoring,
academic-achievement, academic-research, community-management, google-ads,
company-registration, business-registration, corporate-services, secretarial-services,
""")

# Suffixes/patterns for families of denied categories and skills, e.g. french-translator.
DENIED_CATEGORY_SUFFIXES = _words("translator, translation, writing, copywriting, marketing")

# Additional IT skill tags beyond the allowed categories.
ALLOWED_SKILLS = _words("""
C, C++, C#, .NET, ASP.NET, Node.js, Next.js, React.js, Vue.js, PHP, Go Programming,
JavaScript, HTML 5, Machine Learning (ML), Artificial Intelligence (AI),
Testing / QA, Website Testing, UI / User Interface, Microsoft Exchange, IIS,
Power BI, API Development, Software, Web Scraping, Scraping, Selenium WebDriver,
Lambda, Jenkins, GitHub Actions, Ansible, Wazuh, Firewall, VPN, Cybersecurity,
Database, Databases, SQL Server, NoSQL, Elasticsearch, Kafka, RabbitMQ,
Stripe API, Payment Gateway Integration, E-commerce Development ,
Microsoft Power Automate,
""")

DENIED_SKILLS = _words("""
Administrative Support, Virtual Assistant, Executive Assistant, Data Entry,
Copy Typing, Typing, Transcription, Content Writing, Article Writing, Content Creation,
AI Content Writing, AI Content Creation, Copywriting, Ghostwriting, Creative Writing,
Blog, Proofreading, Translating, Voice Talent, Social Media Management,
Influencer Marketing, Customer Support, Customer Service, Delivery, Logistics,
Legal, Accounting, Bookkeeping, Sales, Marketing, Digital Marketing, Recruitment,
Project Management, Management Consulting, Business Management, Compliance,
Video Production, Video Services, Video Editing, Market Research, Financial Research,
Lead Generation, Teaching/Lecturing, Human Resources, Business Development,
Graphic Design, Photography, Data Collection, Research, Finance,
""")

# Strong non-IT signals: skip wherever they appear (title or description).
DENIED_KEYWORDS = _words("""
managing director, management director, llc director, llc owner, llc manager,
llc formation, llc registration, company owner, business owner, owner of indeed,
indeed owner, indeed employer account, indeed account owner, owner of an indeed,
owner of a company, owner of the company, company representative, business representative,
authorized representative, legal representative, local representative,
nominee, nominee director, registered agent, resident agent, registered office,
corporate director, general manager, chief executive officer, chief financial officer,
board director, board member, serve as director, act as director, serve as owner,
act as owner, lend your account, use your account, use your indeed,
government platform, government portal, government portal assistance,
virtual assistant, personal assistant, executive assistant, administrative assistant,
administrative support, administrative assistance, administrative work, administrative task,
administrative tasks, data entry, data entry clerk,
content creator, content creation, content writer, content writing, article writer,
article writing, copywriter, copywriting, ghostwriter, ghostwriting,
social media manager, social media management, influencer, ugc, user generated content,
voice over, voiceover, voice actor, voice talent, translator, translation services,
bookkeeping, bookkeeper, accountant, legal advisor, lawyer, paralegal,
video presenter, appear on camera, call support, delivery rider, customer service representative,
sales representative, sales executive, sales partner, sales manager, commission based,
lead generation partner, referral partnership,
not looking to hire,
asistente virtual, asistente administrativo, entrada de datos, creador de contenido,
redactor de contenido, asistente de gerencia, gerente general,
assistant administratif, assistance administrative, assistant virtuel, saisie de donnees,
creation de contenu, createur de contenu, redacteur, traducteur, comptable,
virtuelle assistenz, datenerfassung, texter, ubersetzer,
""")

# Additional non-IT signals checked in the title (and the title part of the URL).
DENIED_TITLE_KEYWORDS = _words("""
llc, director, owner, representative, partnership, partner wanted, business partner,
administrative, administration, admin assistant, secretary, clerical, office assistant,
receptionist, accountant, accounting, payroll, bookkeeping, tax filing, legal, compliance,
lawyer, writer, writing, blog post, blog article, articles, copywriter, translation,
translate, transcription, proofreading, typing, social media, marketing manager,
digital marketing, sales, salesperson, lead generation, recruiter, recruitment,
interviewer, tutor, tutoring, instructor, teacher, homework, customer support,
customer service, content, business content, video editing, video editor, videographer,
photographer, photography, graphic designer, logo design, animation,
local job, strictly local, local only, locals only, indeed job posting,
gerente, director general, propietario, representante legal, redaccion,
directeur, gerant, proprietaire, assistant administratif, redaction,
""")

ALLOWED_KEYWORDS = _words("""
software, software development, web development, web developer, web app, web application,
web apps, website development, website developer, mobile app, mobile application,
android app, ios app, desktop application, desktop app, browser extension, chrome extension,
full stack, fullstack, frontend, front end, backend, back end, developer, programmer,
programming, coding, codebase, source code, debug, debugging, bug fix, api, rest api,
graphql, sdk, webhook, microservices, saas,
python, django, flask, fastapi, next js, nextjs, react js, reactjs, react native,
react, angular, vue js, vuejs, node js, nodejs, javascript, typescript, php, laravel,
wordpress, shopify, woocommerce, java, spring boot, c++, c#, dotnet, .net, asp net,
golang, ruby on rails, flutter, kotlin, swift ui, swiftui, html, css, sql, mysql,
postgresql, mongodb, redis, firebase, supabase, database, sql server,
machine learning, deep learning, artificial intelligence, ai model, ai agent, ai chatbot,
chatbot, llm, llms, openai, tensorflow, pytorch, computer vision, nlp, neural network,
devops, docker, kubernetes, terraform, ci cd, github actions, jenkins, aws, azure,
google cloud, gcp, cloud infrastructure, cloud migration, cloud deployment, linux,
nginx, server administration, system administration, sysadmin, active directory,
cybersecurity, cyber security, network security, information security, penetration test,
penetration testing, ethical hacking, hacker, from hackers, firewall, vpn, malware,
vulnerability, vulnerabilities, security audit, secure my network, secure network,
data pipeline, data engineering, data engineer, data analysis, data scientist, data science,
etl, power bi, dashboard development, web scraping, scraping, scraper, scrape,
python script, automation script, bash script, shell script, powershell, scripting,
automation, automate, automatiser, firmware, embedded system, embedded systems,
arduino, esp32, iot, robotics programming, unity 3d, unreal engine, game development,
blockchain development, smart contract, plc, scada, qa testing, software testing,
vba, google apps script, n8n, zapier, telegram bot, discord bot, script,
build a website, build website, build an app, build a web, create a website,
create an app, develop a website, develop an app, develop software, fix my website,
fix website, developpement web, developpeur, application web, application mobile,
developper, programmation, developpement logiciel, programacion, programador,
desarrollo web, desarrollo de software, desarrollador, aplicacion web, aplicacion movil,
softwareentwicklung, entwickler, programmierung, webentwicklung,
""")
