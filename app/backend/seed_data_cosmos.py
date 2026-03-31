"""Cosmos DB seed data - populates patterns, tech stacks, and NFR templates."""
import uuid
import logging
import asyncio
from database import _get_container

logger = logging.getLogger(__name__)


def _seed_patterns_sync():
    """Seed architecture patterns into Cosmos DB (sync)."""
    container = _get_container()

    patterns = [
        {
            "id": str(uuid.uuid4()),
            "type": "pattern",
            "name": "Microservices Architecture",
            "description": "Architectural style that structures an application as a collection of loosely coupled, independently deployable services organized around business capabilities.",
            "pros": ["Independent deployment and scaling", "Technology flexibility per service", "Fault isolation", "Team autonomy"],
            "cons": ["Increased operational complexity", "Distributed system challenges", "More difficult to test end-to-end", "Higher infrastructure costs"],
            "best_for": "Large applications with multiple teams, need for independent scaling, long-term evolution",
            "tech_stack": ["Docker", "Kubernetes", "Service Mesh", "API Gateway"],
            "keywords": ["microservices", "distributed", "containers", "scalability", "independence"],
            "category": "Architecture Style",
            "complexity": "High"
        },
        {
            "id": str(uuid.uuid4()),
            "type": "pattern",
            "name": "Monolithic Architecture",
            "description": "Traditional unified application model where all components are tightly integrated and deployed as a single unit.",
            "pros": ["Simple to develop and deploy initially", "Easy to test", "Straightforward debugging", "Lower operational overhead"],
            "cons": ["Difficult to scale specific components", "Technology stack lock-in", "Longer deployment cycles", "Risk of tight coupling"],
            "best_for": "Small to medium applications, MVPs, teams with limited DevOps resources",
            "tech_stack": ["Traditional web frameworks", "Single database"],
            "keywords": ["monolithic", "simple", "single deployment", "traditional"],
            "category": "Architecture Style",
            "complexity": "Low"
        },
        {
            "id": str(uuid.uuid4()),
            "type": "pattern",
            "name": "Event-Driven Architecture",
            "description": "Architecture pattern where system components communicate through events, enabling loose coupling and asynchronous processing.",
            "pros": ["Loose coupling between components", "High scalability", "Supports real-time processing", "Natural fit for event sourcing"],
            "cons": ["Complex event flow tracking", "Eventual consistency challenges", "Debugging can be difficult", "Requires robust event infrastructure"],
            "best_for": "Real-time systems, high-volume data processing, IoT applications",
            "tech_stack": ["Event Grid", "Event Hubs", "Kafka", "RabbitMQ"],
            "keywords": ["events", "async", "real-time", "pub-sub", "messaging"],
            "category": "Architecture Style",
            "complexity": "High"
        },
        {
            "id": str(uuid.uuid4()),
            "type": "pattern",
            "name": "Serverless Architecture",
            "description": "Cloud computing model where the cloud provider manages infrastructure, allowing developers to focus purely on code with automatic scaling.",
            "pros": ["No server management", "Automatic scaling", "Pay only for usage", "Faster time to market"],
            "cons": ["Cold start latency", "Vendor lock-in", "Limited execution duration", "Debugging challenges"],
            "best_for": "Event-driven workloads, variable traffic, microservices, cost-sensitive applications",
            "tech_stack": ["Azure Functions", "AWS Lambda", "API Management"],
            "keywords": ["serverless", "functions", "auto-scaling", "pay-per-use", "faas"],
            "category": "Architecture Style",
            "complexity": "Medium"
        },
        {
            "id": str(uuid.uuid4()),
            "type": "pattern",
            "name": "Layered (N-Tier) Architecture",
            "description": "Traditional architecture organizing components into horizontal layers, each with specific responsibilities.",
            "pros": ["Clear separation of concerns", "Easy to understand", "Testable layers", "Widely adopted pattern"],
            "cons": ["Can become monolithic", "Cross-layer dependencies", "Performance overhead", "Rigid structure"],
            "best_for": "Traditional enterprise applications, CRUD applications, clear domain separation",
            "tech_stack": ["MVC frameworks", "ORM", "Relational databases"],
            "keywords": ["layered", "n-tier", "separation of concerns", "mvc"],
            "category": "Architecture Style",
            "complexity": "Low"
        }
    ]

    for pattern in patterns:
        try:
            container.upsert_item(body=pattern)
            logger.info(f"Seeded pattern: {pattern['name']}")
        except Exception as e:
            logger.error(f"Error seeding pattern {pattern['name']}: {e}")

    logger.info(f"Seeded {len(patterns)} architecture patterns")


def _seed_tech_stacks_sync():
    """Seed tech stacks into Cosmos DB (sync)."""
    container = _get_container()

    tech_stacks = [
        {
            "id": str(uuid.uuid4()),
            "type": "tech_stack",
            "name": "Azure Native Stack",
            "description": "Full Microsoft Azure cloud-native technology stack",
            "components": ["Azure App Service", "Azure SQL Database", "Azure Storage", "Azure Functions", "Application Insights"],
            "use_cases": "Enterprise applications with Azure commitment"
        },
        {
            "id": str(uuid.uuid4()),
            "type": "tech_stack",
            "name": "MEAN Stack",
            "description": "MongoDB, Express.js, Angular, Node.js",
            "components": ["MongoDB", "Express.js", "Angular", "Node.js"],
            "use_cases": "Modern web applications, SPAs, JavaScript-focused teams"
        },
        {
            "id": str(uuid.uuid4()),
            "type": "tech_stack",
            "name": "LAMP Stack",
            "description": "Linux, Apache, MySQL, PHP",
            "components": ["Linux", "Apache", "MySQL", "PHP"],
            "use_cases": "Traditional web applications, content management systems"
        },
        {
            "id": str(uuid.uuid4()),
            "type": "tech_stack",
            "name": "Serverless Stack",
            "description": "Function-as-a-Service based architecture",
            "components": ["Azure Functions", "Cosmos DB", "API Management", "Event Grid"],
            "use_cases": "Event-driven applications, variable workloads, cost optimization"
        }
    ]

    for stack in tech_stacks:
        try:
            container.upsert_item(body=stack)
            logger.info(f"Seeded tech stack: {stack['name']}")
        except Exception as e:
            logger.error(f"Error seeding tech stack {stack['name']}: {e}")

    logger.info(f"Seeded {len(tech_stacks)} tech stacks")


def _seed_nfr_templates_sync():
    """Seed NFR templates into Cosmos DB (sync)."""
    container = _get_container()

    nfr_templates = [
        {
            "id": str(uuid.uuid4()),
            "type": "nfr_template",
            "category": "Performance",
            "name": "Response Time",
            "description": "Maximum acceptable response time for API calls",
            "typical_values": ["<100ms for critical operations", "<500ms for standard operations", "<2s for complex queries"]
        },
        {
            "id": str(uuid.uuid4()),
            "type": "nfr_template",
            "category": "Performance",
            "name": "Throughput",
            "description": "Number of requests the system can handle per second",
            "typical_values": ["100 req/s for small apps", "1000 req/s for medium apps", "10000+ req/s for large apps"]
        },
        {
            "id": str(uuid.uuid4()),
            "type": "nfr_template",
            "category": "Availability",
            "name": "Uptime SLA",
            "description": "Guaranteed system availability percentage",
            "typical_values": ["99.9% (43.2min downtime/month)", "99.95% (21.6min downtime/month)", "99.99% (4.32min downtime/month)"]
        },
        {
            "id": str(uuid.uuid4()),
            "type": "nfr_template",
            "category": "Scalability",
            "name": "Concurrent Users",
            "description": "Number of simultaneous users the system must support",
            "typical_values": ["100 concurrent users", "1,000 concurrent users", "10,000+ concurrent users"]
        },
        {
            "id": str(uuid.uuid4()),
            "type": "nfr_template",
            "category": "Security",
            "name": "Authentication",
            "description": "User authentication and authorization requirements",
            "typical_values": ["OAuth 2.0", "Azure AD", "Multi-factor authentication", "Role-based access control"]
        },
        {
            "id": str(uuid.uuid4()),
            "type": "nfr_template",
            "category": "Security",
            "name": "Data Encryption",
            "description": "Encryption requirements for data at rest and in transit",
            "typical_values": ["TLS 1.3 in transit", "AES-256 at rest", "Key rotation every 90 days"]
        }
    ]

    for nfr in nfr_templates:
        try:
            container.upsert_item(body=nfr)
            logger.info(f"Seeded NFR template: {nfr['category']} - {nfr['name']}")
        except Exception as e:
            logger.error(f"Error seeding NFR template {nfr['name']}: {e}")

    logger.info(f"Seeded {len(nfr_templates)} NFR templates")


def _seed_database_sync():
    """Seed all reference data into Cosmos DB (sync)."""
    logger.info("Starting Cosmos DB seeding...")
    _seed_patterns_sync()
    _seed_tech_stacks_sync()
    _seed_nfr_templates_sync()
    logger.info("Database seeding complete!")


async def seed_database():
    """Seed all reference data into Cosmos DB."""
    try:
        await asyncio.to_thread(_seed_database_sync)
    except Exception as e:
        logger.error(f"Error seeding database: {e}")
        raise
