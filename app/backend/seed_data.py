"""Seed the database with comprehensive architecture patterns, tech stacks, and NFR templates."""
import asyncio
import json
import logging

logger = logging.getLogger(__name__)

async def seed_patterns():
    """Seed architecture patterns."""
    patterns = [
        # Architectural Styles
        {
            "name": "Microservices Architecture",
            "description": "Architectural style that structures an application as a collection of loosely coupled, independently deployable services organized around business capabilities.",
            "pros": [
                "Independent deployment and scaling",
                "Technology flexibility per service",
                "Fault isolation",
                "Team autonomy"
            ],
            "cons": [
                "Increased operational complexity",
                "Distributed system challenges (network latency, consistency)",
                "More difficult to test end-to-end",
                "Higher infrastructure costs"
            ],
            "best_for": "Large applications with multiple teams, need for independent scaling, long-term evolution",
            "tech_stack": ["Docker", "Kubernetes", "Service Mesh", "API Gateway"],
            "keywords": ["microservices", "distributed", "containers", "scalability", "independence"],
            "category": "Architecture Style",
            "complexity": "High"
        },
        {
            "name": "Monolithic Architecture",
            "description": "Traditional unified application model where all components are tightly integrated and deployed as a single unit.",
            "pros": [
                "Simple to develop and deploy initially",
                "Easy to test",
                "Straightforward debugging",
                "Lower operational overhead"
            ],
            "cons": [
                "Difficult to scale specific components",
                "Technology stack lock-in",
                "Longer deployment cycles",
                "Risk of tight coupling"
            ],
            "best_for": "Small to medium applications, MVPs, teams with limited DevOps resources, simple domain",
            "tech_stack": ["Traditional web frameworks", "Single database"],
            "keywords": ["monolithic", "simple", "single deployment", "traditional"],
            "category": "Architecture Style",
            "complexity": "Low"
        },
        {
            "name": "Event-Driven Architecture",
            "description": "Architecture pattern where system components communicate through events, enabling loose coupling and asynchronous processing.",
            "pros": [
                "Loose coupling between components",
                "High scalability and responsiveness",
                "Supports real-time processing",
                "Natural fit for event sourcing"
            ],
            "cons": [
                "Complex event flow tracking",
                "Eventual consistency challenges",
                "Debugging can be difficult",
                "Requires robust event infrastructure"
            ],
            "best_for": "Real-time systems, high-volume data processing, IoT applications, event sourcing needs",
            "tech_stack": ["Event Grid", "Event Hubs", "Kafka", "RabbitMQ"],
            "keywords": ["events", "async", "real-time", "pub-sub", "messaging"],
            "category": "Architecture Style",
            "complexity": "High"
        },
        {
            "name": "Serverless Architecture",
            "description": "Cloud computing model where the cloud provider manages infrastructure, allowing developers to focus purely on code with automatic scaling.",
            "pros": [
                "No server management",
                "Automatic scaling",
                "Pay only for actual usage",
                "Faster time to market"
            ],
            "cons": [
                "Cold start latency",
                "Vendor lock-in",
                "Limited execution duration",
                "Debugging challenges"
            ],
            "best_for": "Event-driven workloads, variable traffic, microservices, cost-sensitive applications",
            "tech_stack": ["Azure Functions", "AWS Lambda", "API Management"],
            "keywords": ["serverless", "functions", "auto-scaling", "pay-per-use", "faas"],
            "category": "Architecture Style",
            "complexity": "Medium"
        },
        {
            "name": "Layered (N-Tier) Architecture",
            "description": "Traditional architecture organizing components into horizontal layers, each with specific responsibilities.",
            "pros": [
                "Clear separation of concerns",
                "Easy to understand and maintain",
                "Reusable layers",
                "Industry standard pattern"
            ],
            "cons": [
                "Can lead to tight coupling between layers",
                "Potential performance overhead",
                "Changes may require updates across layers",
                "Risk of anemic domain model"
            ],
            "best_for": "Enterprise applications, CRUD applications, teams familiar with traditional development",
            "tech_stack": ["MVC frameworks", "ORM", "Relational databases"],
            "keywords": ["layered", "n-tier", "presentation", "business logic", "data access"],
            "category": "Architecture Style",
            "complexity": "Low"
        },
        {
            "name": "Hexagonal Architecture (Ports and Adapters)",
            "description": "Architecture pattern that isolates core business logic from external concerns through ports (interfaces) and adapters (implementations).",
            "pros": [
                "Highly testable",
                "Technology-independent core",
                "Flexible integration points",
                "Clear boundaries"
            ],
            "cons": [
                "Additional abstraction layers",
                "More code to write initially",
                "Learning curve",
                "Can be over-engineering for simple apps"
            ],
            "best_for": "Complex business domains, long-lived applications, need for technology flexibility",
            "tech_stack": ["Dependency injection", "Interface-based design"],
            "keywords": ["hexagonal", "ports", "adapters", "clean architecture", "ddd"],
            "category": "Architecture Style",
            "complexity": "Medium"
        },
        
        # Integration Patterns
        {
            "name": "API Gateway Pattern",
            "description": "Single entry point for all client requests that routes to appropriate microservices and handles cross-cutting concerns.",
            "pros": [
                "Centralized authentication and authorization",
                "Request routing and composition",
                "Rate limiting and throttling",
                "Protocol translation"
            ],
            "cons": [
                "Single point of failure",
                "Potential bottleneck",
                "Additional latency",
                "Requires careful management"
            ],
            "best_for": "Microservices architectures, mobile backends, public APIs, multi-channel access",
            "tech_stack": ["Azure API Management", "Kong", "AWS API Gateway", "Apigee"],
            "keywords": ["api gateway", "routing", "authentication", "rate limiting"],
            "category": "Integration Pattern",
            "complexity": "Medium"
        },
        {
            "name": "Backend for Frontend (BFF)",
            "description": "Pattern where separate backend services are created for different frontend applications or channels.",
            "pros": [
                "Optimized for specific client needs",
                "Reduced payload size",
                "Channel-specific security",
                "Independent evolution"
            ],
            "cons": [
                "Code duplication risk",
                "Multiple backends to maintain",
                "Coordination overhead",
                "Potential inconsistencies"
            ],
            "best_for": "Multi-channel applications (web, mobile, IoT), different client requirements, team autonomy",
            "tech_stack": ["GraphQL", "REST APIs", "API Gateway"],
            "keywords": ["bff", "frontend", "backend", "mobile", "web"],
            "category": "Integration Pattern",
            "complexity": "Medium"
        },
        {
            "name": "Saga Pattern",
            "description": "Manages distributed transactions by breaking them into a sequence of local transactions with compensating actions.",
            "pros": [
                "Enables distributed transactions",
                "Maintains data consistency",
                "Supports long-running processes",
                "Failure recovery"
            ],
            "cons": [
                "Complex to implement",
                "Requires compensating transactions",
                "Debugging challenges",
                "Eventual consistency"
            ],
            "best_for": "Distributed transactions across microservices, e-commerce workflows, complex business processes",
            "tech_stack": ["Event-driven messaging", "State machines", "Workflow engines"],
            "keywords": ["saga", "distributed transaction", "compensation", "orchestration"],
            "category": "Integration Pattern",
            "complexity": "High"
        },
        
        # Data Patterns
        {
            "name": "CQRS (Command Query Responsibility Segregation)",
            "description": "Pattern that separates read and write operations into different models, optimizing each for its specific use case.",
            "pros": [
                "Optimized read and write models",
                "Scalability for reads and writes independently",
                "Simplified queries",
                "Supports event sourcing"
            ],
            "cons": [
                "Increased complexity",
                "Eventual consistency",
                "More code to maintain",
                "Learning curve"
            ],
            "best_for": "High-read/write ratio differences, complex domains, event sourcing, performance-critical systems",
            "tech_stack": ["Event sourcing", "Separate read/write databases", "Message queues"],
            "keywords": ["cqrs", "command", "query", "event sourcing", "separation"],
            "category": "Data Pattern",
            "complexity": "High"
        },
        {
            "name": "Database per Service",
            "description": "Each microservice owns its database, ensuring loose coupling and independent data evolution.",
            "pros": [
                "Service independence",
                "Technology choice flexibility",
                "Isolation and resilience",
                "Easier scaling"
            ],
            "cons": [
                "Data consistency challenges",
                "Complex queries across services",
                "Data duplication",
                "Transaction management"
            ],
            "best_for": "Microservices architecture, service autonomy, polyglot persistence needs",
            "tech_stack": ["Multiple database types", "Event-driven sync"],
            "keywords": ["database per service", "microservices", "data isolation"],
            "category": "Data Pattern",
            "complexity": "High"
        },
        {
            "name": "Shared Database",
            "description": "Multiple services access the same database, enabling easy data sharing but creating coupling.",
            "pros": [
                "Simple data access",
                "ACID transactions",
                "Easier queries across data",
                "No data duplication"
            ],
            "cons": [
                "Service coupling",
                "Difficult to scale independently",
                "Schema changes affect all services",
                "Deployment coordination needed"
            ],
            "best_for": "Small applications, transitioning from monolith, tightly related services",
            "tech_stack": ["Relational databases", "Shared schema"],
            "keywords": ["shared database", "coupling", "single database"],
            "category": "Data Pattern",
            "complexity": "Low"
        },
        
        # Processing Patterns
        {
            "name": "Batch Processing",
            "description": "Processing large volumes of data in scheduled batches, optimized for throughput over latency.",
            "pros": [
                "Efficient for large datasets",
                "Resource optimization",
                "Simpler error handling",
                "Cost-effective"
            ],
            "cons": [
                "High latency",
                "Not suitable for real-time needs",
                "Scheduled execution only",
                "Resource intensive"
            ],
            "best_for": "ETL processes, data warehousing, reporting, non-time-sensitive processing",
            "tech_stack": ["Azure Batch", "Spark", "Hadoop", "Data Factory"],
            "keywords": ["batch", "etl", "scheduled", "bulk processing"],
            "category": "Processing Pattern",
            "complexity": "Medium"
        },
        {
            "name": "Stream Processing",
            "description": "Continuous processing of data streams in real-time, enabling immediate insights and actions.",
            "pros": [
                "Real-time processing",
                "Low latency",
                "Scalable",
                "Immediate insights"
            ],
            "cons": [
                "Complex to implement",
                "Harder to debug",
                "Requires streaming infrastructure",
                "State management challenges"
            ],
            "best_for": "Real-time analytics, IoT, fraud detection, monitoring, real-time recommendations",
            "tech_stack": ["Azure Stream Analytics", "Kafka Streams", "Flink", "Spark Streaming"],
            "keywords": ["stream", "real-time", "continuous", "event processing"],
            "category": "Processing Pattern",
            "complexity": "High"
        },
        
        # Resilience Patterns
        {
            "name": "Circuit Breaker",
            "description": "Prevents cascading failures by detecting failures and temporarily blocking requests to failing services.",
            "pros": [
                "Prevents cascade failures",
                "Fast failure detection",
                "Automatic recovery",
                "System stability"
            ],
            "cons": [
                "Additional complexity",
                "Configuration tuning needed",
                "Monitoring requirements",
                "False positives possible"
            ],
            "best_for": "Microservices, external API calls, unreliable dependencies, high availability needs",
            "tech_stack": ["Polly", "Resilience4j", "Hystrix"],
            "keywords": ["circuit breaker", "resilience", "fault tolerance", "failure"],
            "category": "Resilience Pattern",
            "complexity": "Medium"
        },
        {
            "name": "Retry Pattern",
            "description": "Automatically retries failed operations with configurable backoff strategies.",
            "pros": [
                "Handles transient failures",
                "Simple to implement",
                "Improves reliability",
                "Configurable strategies"
            ],
            "cons": [
                "Can increase latency",
                "May overwhelm failing services",
                "Idempotency required",
                "Not suitable for all failures"
            ],
            "best_for": "Transient failures, network issues, rate limiting, cloud services",
            "tech_stack": ["Built into most frameworks", "Polly", "Spring Retry"],
            "keywords": ["retry", "transient", "backoff", "resilience"],
            "category": "Resilience Pattern",
            "complexity": "Low"
        },
        {
            "name": "Bulkhead Pattern",
            "description": "Isolates resources to prevent failures in one area from affecting the entire system.",
            "pros": [
                "Failure isolation",
                "Resource protection",
                "Predictable degradation",
                "Critical path protection"
            ],
            "cons": [
                "Resource overhead",
                "Complex configuration",
                "May underutilize resources",
                "Monitoring complexity"
            ],
            "best_for": "Multi-tenant systems, critical services, resource protection, high availability",
            "tech_stack": ["Thread pools", "Connection pools", "Rate limiters"],
            "keywords": ["bulkhead", "isolation", "resource", "partition"],
            "category": "Resilience Pattern",
            "complexity": "Medium"
        },
        
        # Deployment Patterns
        {
            "name": "Blue-Green Deployment",
            "description": "Maintains two identical production environments, switching traffic between them for zero-downtime deployments.",
            "pros": [
                "Zero downtime",
                "Easy rollback",
                "Production testing",
                "Risk reduction"
            ],
            "cons": [
                "Double infrastructure cost",
                "Database migration challenges",
                "Resource intensive",
                "Complex orchestration"
            ],
            "best_for": "Critical applications, frequent deployments, need for instant rollback",
            "tech_stack": ["Load balancers", "Container orchestration", "CI/CD"],
            "keywords": ["blue-green", "deployment", "zero downtime", "rollback"],
            "category": "Deployment Pattern",
            "complexity": "Medium"
        },
        {
            "name": "Canary Deployment",
            "description": "Gradually rolls out changes to a small subset of users before full deployment, enabling early issue detection.",
            "pros": [
                "Risk mitigation",
                "Real user testing",
                "Gradual rollout",
                "Easy rollback"
            ],
            "cons": [
                "Complex routing",
                "Monitoring requirements",
                "Slower deployment",
                "Version management"
            ],
            "best_for": "Risk-averse deployments, large user bases, feature testing, critical systems",
            "tech_stack": ["Feature flags", "Traffic routing", "Monitoring"],
            "keywords": ["canary", "gradual", "rollout", "testing"],
            "category": "Deployment Pattern",
            "complexity": "Medium"
        },
        
        # Caching Patterns
        {
            "name": "Cache-Aside Pattern",
            "description": "Application manages cache explicitly, loading data on cache miss and updating cache on data changes.",
            "pros": [
                "Simple to implement",
                "Cache only what's needed",
                "Resilient to cache failures",
                "Fine-grained control"
            ],
            "cons": [
                "Application complexity",
                "Cache consistency challenges",
                "Initial request latency",
                "Stale data risk"
            ],
            "best_for": "Read-heavy workloads, expensive queries, frequently accessed data",
            "tech_stack": ["Redis", "Memcached", "Azure Cache"],
            "keywords": ["cache", "cache-aside", "lazy loading", "performance"],
            "category": "Performance Pattern",
            "complexity": "Low"
        },
        {
            "name": "Content Delivery Network (CDN)",
            "description": "Distributed network of servers that cache and deliver content from locations closer to end users.",
            "pros": [
                "Reduced latency",
                "Lower bandwidth costs",
                "Global scalability",
                "DDoS protection"
            ],
            "cons": [
                "Additional cost",
                "Cache invalidation complexity",
                "Not suitable for dynamic content",
                "Configuration complexity"
            ],
            "best_for": "Static content delivery, global users, media streaming, high traffic sites",
            "tech_stack": ["Azure CDN", "CloudFront", "Cloudflare", "Akamai"],
            "keywords": ["cdn", "edge", "content delivery", "global", "caching"],
            "category": "Performance Pattern",
            "complexity": "Low"
        }
    ]
    
    async with aiosqlite.connect(DB_PATH) as db:
        for pattern in patterns:
            await db.execute("""
                INSERT OR IGNORE INTO patterns 
                (name, description, pros, cons, best_for, tech_stack, keywords, category, complexity)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                pattern["name"],
                pattern["description"],
                json.dumps(pattern["pros"]),
                json.dumps(pattern["cons"]),
                pattern["best_for"],
                json.dumps(pattern["tech_stack"]),
                json.dumps(pattern["keywords"]),
                pattern["category"],
                pattern["complexity"]
            ))
        await db.commit()
        print(f"✅ Seeded {len(patterns)} architecture patterns")

async def seed_tech_stacks():
    """Seed technology stacks."""
    tech_stacks = [
        {
            "name": "Azure Cloud Native",
            "description": "Full Azure cloud-native stack for scalable applications",
            "components": [
                "Azure App Service",
                "Azure Functions",
                "Azure SQL Database",
                "Azure Storage",
                "Azure Service Bus",
                "Azure API Management",
                "Azure Container Apps"
            ],
            "use_cases": "Cloud-native applications, microservices, serverless, enterprise apps"
        },
        {
            "name": "AWS Cloud Native",
            "description": "Amazon Web Services cloud-native stack",
            "components": [
                "EC2",
                "Lambda",
                "RDS",
                "S3",
                "SQS/SNS",
                "API Gateway",
                "ECS/EKS"
            ],
            "use_cases": "AWS-based cloud applications, microservices, serverless"
        },
        {
            "name": "MEAN Stack",
            "description": "JavaScript full-stack for web applications",
            "components": [
                "MongoDB",
                "Express.js",
                "Angular",
                "Node.js"
            ],
            "use_cases": "Single-page applications, real-time apps, JavaScript-based development"
        },
        {
            "name": ".NET Stack",
            "description": "Microsoft .NET ecosystem for enterprise applications",
            "components": [
                ".NET 8",
                "ASP.NET Core",
                "Entity Framework",
                "SQL Server",
                "Azure"
            ],
            "use_cases": "Enterprise applications, Windows-based systems, Microsoft ecosystem"
        },
        {
            "name": "Python Data Stack",
            "description": "Python-based stack for data processing and ML",
            "components": [
                "FastAPI/Django",
                "PostgreSQL",
                "Pandas",
                "NumPy",
                "Scikit-learn",
                "TensorFlow/PyTorch"
            ],
            "use_cases": "Data processing, machine learning, AI applications, APIs"
        },
        {
            "name": "Java Enterprise",
            "description": "Java-based enterprise application stack",
            "components": [
                "Spring Boot",
                "Hibernate",
                "PostgreSQL/Oracle",
                "Apache Kafka",
                "Kubernetes"
            ],
            "use_cases": "Large enterprise applications, banking, high-transaction systems"
        },
        {
            "name": "Modern Frontend",
            "description": "Modern JavaScript frontend stack",
            "components": [
                "React/Vue/Svelte",
                "TypeScript",
                "Vite",
                "Tailwind CSS",
                "REST/GraphQL"
            ],
            "use_cases": "Modern web applications, SPAs, progressive web apps"
        },
        {
            "name": "Kubernetes Native",
            "description": "Container orchestration stack",
            "components": [
                "Kubernetes",
                "Docker",
                "Helm",
                "Istio",
                "Prometheus",
                "Grafana"
            ],
            "use_cases": "Microservices, container orchestration, cloud-native apps"
        }
    ]
    
    async with aiosqlite.connect(DB_PATH) as db:
        for stack in tech_stacks:
            await db.execute("""
                INSERT OR IGNORE INTO tech_stacks 
                (name, description, components, use_cases)
                VALUES (?, ?, ?, ?)
            """, (
                stack["name"],
                stack["description"],
                json.dumps(stack["components"]),
                stack["use_cases"]
            ))
        await db.commit()
        print(f"✅ Seeded {len(tech_stacks)} technology stacks")

async def seed_nfr_templates():
    """Seed NFR templates."""
    nfr_templates = [
        {
            "category": "Performance",
            "name": "Response Time",
            "description": "Maximum acceptable time for system to respond to requests",
            "typical_values": [
                "API calls: <200ms",
                "Page load: <2s",
                "Database queries: <100ms",
                "Batch processing: Complete within SLA window"
            ]
        },
        {
            "category": "Performance",
            "name": "Throughput",
            "description": "Number of transactions or operations system can handle per time unit",
            "typical_values": [
                "1000 requests/second",
                "10000 concurrent users",
                "1M transactions/day"
            ]
        },
        {
            "category": "Availability",
            "name": "Uptime",
            "description": "Percentage of time system is operational and accessible",
            "typical_values": [
                "99.9% (43.2 min downtime/month)",
                "99.95% (21.6 min downtime/month)",
                "99.99% (4.32 min downtime/month)",
                "99.999% (26 sec downtime/month)"
            ]
        },
        {
            "category": "Availability",
            "name": "Recovery Time",
            "description": "Time to restore service after failure",
            "typical_values": [
                "RTO (Recovery Time Objective): <1 hour",
                "RPO (Recovery Point Objective): <15 minutes data loss",
                "MTTR (Mean Time To Repair): <30 minutes"
            ]
        },
        {
            "category": "Scalability",
            "name": "Horizontal Scaling",
            "description": "Ability to add more instances to handle increased load",
            "typical_values": [
                "Auto-scale from 2 to 20 instances",
                "Handle 10x traffic increase",
                "Scale out in <5 minutes"
            ]
        },
        {
            "category": "Scalability",
            "name": "Data Volume",
            "description": "Amount of data system must handle",
            "typical_values": [
                "100GB initial, 1TB growth/year",
                "10M records/day",
                "1PB storage capacity"
            ]
        },
        {
            "category": "Security",
            "name": "Authentication & Authorization",
            "description": "User identity verification and access control",
            "typical_values": [
                "Multi-factor authentication required",
                "OAuth 2.0 / OpenID Connect",
                "Role-based access control (RBAC)",
                "Session timeout: 15 minutes"
            ]
        },
        {
            "category": "Security",
            "name": "Data Protection",
            "description": "Protecting data confidentiality and integrity",
            "typical_values": [
                "Encryption at rest (AES-256)",
                "Encryption in transit (TLS 1.3)",
                "PII data masked in logs",
                "Compliance: GDPR, HIPAA, SOC2"
            ]
        },
        {
            "category": "Reliability",
            "name": "Error Rate",
            "description": "Acceptable percentage of failed requests",
            "typical_values": [
                "Error rate <0.1%",
                "No silent failures",
                "Comprehensive error logging",
                "Automated alerting on anomalies"
            ]
        },
        {
            "category": "Reliability",
            "name": "Data Integrity",
            "description": "Ensuring data accuracy and consistency",
            "typical_values": [
                "ACID transactions where needed",
                "Data validation on input",
                "Checksums for data transfer",
                "Regular data integrity audits"
            ]
        },
        {
            "category": "Maintainability",
            "name": "Code Quality",
            "description": "Standards for code maintainability",
            "typical_values": [
                "Test coverage >80%",
                "Code review required",
                "Automated CI/CD pipeline",
                "Documentation for all APIs"
            ]
        },
        {
            "category": "Maintainability",
            "name": "Monitoring & Observability",
            "description": "System health visibility and diagnostics",
            "typical_values": [
                "Centralized logging",
                "Distributed tracing",
                "Real-time dashboards",
                "Automated alerting",
                "APM (Application Performance Monitoring)"
            ]
        },
        {
            "category": "Usability",
            "name": "User Experience",
            "description": "Quality of user interaction with system",
            "typical_values": [
                "Intuitive UI/UX",
                "Accessibility (WCAG 2.1 AA)",
                "Mobile responsive",
                "Localization support"
            ]
        },
        {
            "category": "Cost",
            "name": "Budget Constraints",
            "description": "Financial limits for infrastructure and operations",
            "typical_values": [
                "Initial: $5K-10K/month",
                "Operational: $20K-50K/month at scale",
                "Cost per transaction: <$0.01",
                "Auto-scaling cost optimization"
            ]
        }
    ]
    
    async with aiosqlite.connect(DB_PATH) as db:
        for nfr in nfr_templates:
            await db.execute("""
                INSERT OR IGNORE INTO nfr_templates 
                (category, name, description, typical_values)
                VALUES (?, ?, ?, ?)
            """, (
                nfr["category"],
                nfr["name"],
                nfr["description"],
                json.dumps(nfr["typical_values"])
            ))
        await db.commit()
        print(f"✅ Seeded {len(nfr_templates)} NFR templates")

async def main():
    """Run all seed operations."""
    print("🌱 Starting database seeding...")
    await seed_patterns()
    await seed_tech_stacks()
    await seed_nfr_templates()
    print("✅ Database seeding complete!")

if __name__ == "__main__":
    asyncio.run(main())

async def seed_database():
    """Initialize and seed the database with all default data."""
    try:
        # TODO: Implement Cosmos DB seeding
        # For now, skip seeding - containers will be empty
        logger.info("Skipping database seeding (Cosmos DB migration in progress)")
        logger.info("TODO: Implement seed data for Cosmos DB")
        pass
    except Exception as e:
        logger.error(f"Error seeding database: {e}")
        raise
