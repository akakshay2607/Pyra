"""Service catalogue used by service_detail views."""

SERVICES_DATA = {
    'custom-web-applications': {
        'title': 'Custom Web Applications',
        'subtitle': 'Scalable Django solutions built for your exact workflow',
        'icon': 'fas fa-laptop-code',
        'description': '''
            We specialize in building custom web applications using Django that are tailored to your specific business needs. 
            Our solutions include robust authentication, payment processing, admin dashboards, and deployment pipelines.
        ''',
        'features': [
            'B2B dashboards & portals',
            'Marketplaces & booking engines',
            'REST & GraphQL APIs',
            'User authentication & authorization',
            'Payment integration',
            'Admin dashboards',
            'Deployment pipelines'
        ],
        'process': [
            {
                'step': 1,
                'title': 'Discovery',
                'description': 'We start by understanding your business requirements and goals.'
            },
            {
                'step': 2,
                'title': 'Design',
                'description': 'Our team creates wireframes and prototypes for your approval.'
            },
            {
                'step': 3,
                'title': 'Development',
                'description': 'We build your application using best practices and modern technologies.'
            },
            {
                'step': 4,
                'title': 'Testing',
                'description': 'Rigorous testing ensures your application is bug-free and secure.'
            },
            {
                'step': 5,
                'title': 'Deployment',
                'description': 'We deploy your application and provide ongoing support.'
            }
        ],
        'technologies': [
            {'name': 'Django', 'icon': 'fab fa-python'},
            {'name': 'PostgreSQL', 'icon': 'fas fa-database'},
            {'name': 'Docker', 'icon': 'fab fa-docker'},
            {'name': 'AWS', 'icon': 'fab fa-aws'},
            {'name': 'React', 'icon': 'fab fa-react'}
        ]
    },
    'desktop-software': {
        'title': 'Desktop Software',
        'subtitle': 'Cross-platform desktop apps that work offline and sync when online',
        'icon': 'fas fa-desktop',
        'description': '''
            We develop cross-platform desktop applications using PySide6, PyQt, and Tkinter that run seamlessly on Windows, macOS, and Linux. 
            Our desktop solutions are perfect for internal tools, client-installed applications, and systems that need to work offline.
        ''',
        'features': [
            'Windows / macOS / Linux installers',
            'Auto-updater & telemetry baked-in',
            'Offline functionality',
            'Data synchronization',
            'Cross-platform compatibility'
        ],
        'process': [
            {
                'step': 1,
                'title': 'Requirements Analysis',
                'description': 'We analyze your specific desktop application needs.'
            },
            {
                'step': 2,
                'title': 'UI/UX Design',
                'description': 'Creating intuitive interfaces for desktop environments.'
            },
            {
                'step': 3,
                'title': 'Development',
                'description': 'Building the application using the best framework for your needs.'
            },
            {
                'step': 4,
                'title': 'Packaging',
                'description': 'Creating installers for all target platforms.'
            },
            {
                'step': 5,
                'title': 'Maintenance',
                'description': 'Providing updates and support for your application.'
            }
        ],
        'technologies': [
            {'name': 'PySide6', 'icon': 'fab fa-python'},
            {'name': 'PyQt', 'icon': 'fab fa-python'},
            {'name': 'Tkinter', 'icon': 'fab fa-python'},
            {'name': 'Electron', 'icon': 'fab fa-electron'}
        ],
        'project_videos' : [
            {'url':'https://www.youtube-nocookie.com/embed/Qt5NNUIeNno',
             'video_id':'0vsuc79AFNY',
             'title':"OPD Management System ",
             "description":"Streamline your clinic operations with our comprehensive OPD Management System! This video demonstrates all key features including patient registration, family management, digital prescriptions, inventory tracking, and detailed reporting."},
            {'url':'https://www.youtube-nocookie.com/embed/90z0yErFAZM',
            'title':"Invoice pdf parser",
            'video_id':'atbnblspOSc',
            "description":"Successfully developed a Python-based application to automate the extraction of data from invoice PDFs into an Excel file."},
        ]
    },
    # Add these to the services_data dictionary
    'automation-ai': {
        'title': 'Automation & AI',
        'subtitle': 'Scripts, bots & ML models that save hours every day',
        'icon': 'fas fa-robot',
        'description': '''
            Our automation and AI solutions help businesses streamline operations and gain insights from data. 
            We develop custom scripts, bots, and machine learning models that automate repetitive tasks and 
            provide actionable insights from your data.
        ''',
        'features': [
            'Web scraping & data ingestion',
            'Invoice / receipt OCR',
            'Predictive analytics',
            'Process automation',
            'Data visualization'
        ],
        'process': [
            # Add process steps similar to other services
        ],
        'technologies': [
            {'name': 'Python', 'icon': 'fab fa-python'},
            {'name': 'TensorFlow', 'icon': 'fas fa-brain'},
            {'name': 'Selenium', 'icon': 'fab fa-firefox'},
            {'name': 'Pandas', 'icon': 'fas fa-table'}
        ],
        'project_videos' : [
            {'url':'https://www.youtube-nocookie.com/embed/Qt5NNUIeNno',
             'video_id':'K0qYUu0v3xs',
             'title':"Flipkart Automation",
             "description":"Automated OTP reading and Invoices downloading from flipkart"},
            # {'url':'https://www.youtube-nocookie.com/embed/90z0yErFAZM',
            # 'title':"Daily current affairs Bot",
            # 'video_id':'90z0yErFAZM',
            # "description":"Current affairs bot for competitive academy"},
        ]
    },
    'data-scraping-mining': {
        'title': 'Data Scraping & Mining',
        'subtitle': 'Desktop apps that scrape, clean, and mine data without coding',
        'icon': 'fas fa-database',
        'description': '''
            We deliver powerful desktop applications that allow you to scrape, clean, and mine web or internal 
            data without writing code or owning servers. Our tools make data collection and processing accessible 
            to everyone in your organization.
        ''',
        'features': [
            'Data cleaning tools',
            'Offline data processing',
            'Automated scheduling',
            'Multiple export formats'
        ],
        'process': [
            # Add process steps similar to other services
        ],
        'technologies': [
            {'name': 'BeautifulSoup', 'icon': 'fas fa-code'},
            {'name': 'Scrapy', 'icon': 'fas fa-spider'},
            {'name': 'Pandas', 'icon': 'fas fa-table'},
            {'name': 'Tkinter', 'icon': 'fab fa-python'}
        ]
    },
    'android-automation': {
        'title': 'Android Automation via ADB',
        'subtitle': 'Lightweight apps that hide ADB behind a clean GUI',
        'icon': 'fas fa-mobile-alt',
        'description': '''
            We develop lightweight applications that hide the complexity of ADB (Android Debug Bridge) behind 
            a clean, user-friendly GUI. Our tools make it easy to automate Android devices without technical expertise.
        ''',
        'features': [
            'Device automation',
            'App testing tools',
            'Data extraction',
            'Bulk operations'
        ],
        'process': [
            # Add process steps similar to other services
        ],
        'technologies': [
            {'name': 'ADB', 'icon': 'fab fa-android'},
            {'name': 'Python', 'icon': 'fab fa-python'},
            {'name': 'PySide6', 'icon': 'fab fa-python'},
            {'name': 'Uiautomator', 'icon': 'fas fa-robot'}
        ]
    },
    'telegram-bots': {
        'title': 'Custom Telegram Bots',
        'subtitle': 'Telegram Bots as per your needs!',
        'icon': 'fas fa-comments',
        'description': '''
            We create custom Telegram bots using the Telegram API to meet your specific requirements. 
            Our bots can handle customer service, notifications, content delivery, and much more.
        ''',
        'features': [
            'Custom bot development',
            'API integration',
            'Interactive commands',
            'Notification systems',
            'Content delivery'
        ],
        'process': [
            # Add process steps similar to other services
        ],
        'technologies': [
            {'name': 'Python', 'icon': 'fab fa-python'},
            {'name': 'Telegram API', 'icon': 'fab fa-telegram'},
            {'name': 'Webhooks', 'icon': 'fas fa-plug'},
            {'name': 'Databases', 'icon': 'fas fa-database'}
        ],
        'project_videos' : [
            {'url':'https://www.youtube-nocookie.com/embed/Qt5NNUIeNno',
             'video_id':'Qt5NNUIeNno',
             'title':"Flight booking bot",
             "description":"Created Flights Inquiry Telegram bot. To automate the lead generation process"},
            {'url':'https://www.youtube-nocookie.com/embed/90z0yErFAZM',
            'title':"Daily current affairs Bot",
            'video_id':'90z0yErFAZM',
            "description":"Current affairs bot for competitive academy"},
        ]
    }
,
    'mvp-kick-start': {
        'title': 'MVP Kick-Start',
        'subtitle': 'Go from zero to a working prototype in 2-4 weeks',
        'icon': 'fas fa-rocket',
        'description': (
            "We define scope, design, build, and deploy a working prototype in 2-4 weeks "
            "so you can validate the market fast. The kick-start includes user-story mapping "
            "and wireframes, CI/CD and cloud setup from day one, and a post-launch scaling roadmap."
        ),
        'features': [
            'User-story mapping & wireframes',
            'CI/CD & cloud setup from day 1',
            'Post-launch scaling roadmap',
            'Working prototype in 2-4 weeks',
        ],
        'process': [
            {'step': 1, 'title': 'Scope', 'description': 'We map user stories and agree a tight MVP scope.'},
            {'step': 2, 'title': 'Design', 'description': 'Wireframes and a simple prototype for your approval.'},
            {'step': 3, 'title': 'Build', 'description': 'We build and deploy the first version quickly.'},
            {'step': 4, 'title': 'Launch', 'description': 'You get a working prototype plus a scaling roadmap.'},
        ],
        'technologies': [
            {'name': 'Django', 'icon': 'fab fa-python'},
            {'name': 'PostgreSQL', 'icon': 'fas fa-database'},
            {'name': 'Docker', 'icon': 'fab fa-docker'},
            {'name': 'AWS', 'icon': 'fab fa-aws'},
        ],
    },
}

