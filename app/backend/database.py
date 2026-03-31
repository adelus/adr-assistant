"""
Cosmos DB database module for ADR Assistant.
Uses synchronous SDK with asyncio.to_thread() for compatibility.
"""
import os
import uuid
import asyncio
from datetime import datetime, timezone
from typing import List, Dict, Optional
from azure.cosmos import CosmosClient
from azure.identity import DefaultAzureCredential
import logging

logger = logging.getLogger(__name__)

# Cosmos DB Configuration
COSMOS_ACCOUNT = os.getenv("AZURE_COSMOSDB_ACCOUNT", "")
COSMOS_ENDPOINT = os.getenv("AZURE_COSMOSDB_ENDPOINT", f"https://{COSMOS_ACCOUNT}.documents.azure.com:443/")
ADR_DATABASE = os.getenv("AZURE_ADR_DATABASE", "adr-database")
ADR_CONTAINER = os.getenv("AZURE_ADR_CONTAINER", "adr-data")

# Global client (initialized on first use)
_cosmos_client = None
_container = None


def _get_cosmos_client():
    """Get or create Cosmos DB client with managed identity (sync)."""
    global _cosmos_client
    if _cosmos_client is None:
        credential = DefaultAzureCredential()
        _cosmos_client = CosmosClient(COSMOS_ENDPOINT, credential=credential)
    return _cosmos_client


def _get_container(container_name: str = ADR_CONTAINER):
    """Get Cosmos DB container (sync)."""
    global _container
    if _container is None:
        client = _get_cosmos_client()
        database = client.get_database_client(ADR_DATABASE)
        _container = database.get_container_client(container_name)
    return _container


async def get_container(container_name: str = ADR_CONTAINER):
    """Get Cosmos DB container (async wrapper)."""
    return await asyncio.to_thread(_get_container, container_name)


def init_db():
    """
    Initialize database - for Cosmos DB, containers are created via Bicep.
    This function is kept for compatibility with existing code.
    """
    print(f"Using Cosmos DB: {COSMOS_ENDPOINT}")
    print(f"Database: {ADR_DATABASE}, Container: {ADR_CONTAINER}")


# Initialize on import (compatibility)
init_db()


def _save_adr_sync(title: str, context: str, problem: str, budget: str,
                   timeline: str, tech_stack: str, nfrs: str, options: list) -> str:
    """Save ADR to Cosmos DB (sync)."""
    container = _get_container()
    adr_id = str(uuid.uuid4())
    document = {
        'id': adr_id,
        'type': 'adr',
        'title': title,
        'context': context,
        'problem': problem,
        'budget': budget,
        'timeline': timeline,
        'tech_stack': tech_stack,
        'nfrs': nfrs,
        'options': options,
        'status': 'draft',
        'created_at': datetime.now(timezone.utc).isoformat(),
        'updated_at': datetime.now(timezone.utc).isoformat()
    }
    container.create_item(body=document)
    return adr_id


async def save_adr(title: str, context: str, problem: str, budget: str,
                   timeline: str, tech_stack: str, nfrs: str, options: list) -> str:
    """Save ADR to Cosmos DB."""
    return await asyncio.to_thread(
        _save_adr_sync, title, context, problem, budget, timeline, tech_stack, nfrs, options
    )


def _get_all_adrs_sync() -> List[Dict]:
    """Get all ADRs from Cosmos DB (sync)."""
    container = _get_container()
    query = "SELECT c.id, c.title, c.context, c.problem, c.status, c.created_at FROM c WHERE c.type = 'adr' ORDER BY c.created_at DESC"
    items = list(container.query_items(query=query, enable_cross_partition_query=True))
    return items


async def get_all_adrs() -> List[Dict]:
    """Get all ADRs from Cosmos DB."""
    return await asyncio.to_thread(_get_all_adrs_sync)


def _get_adr_by_id_sync(adr_id: str) -> Optional[Dict]:
    """Get specific ADR by ID from Cosmos DB (sync)."""
    container = _get_container()
    try:
        item = container.read_item(item=adr_id, partition_key=adr_id)
        return item
    except Exception as e:
        logger.error(f"Error fetching ADR {adr_id}: {e}")
        return None


async def get_adr_by_id(adr_id: str) -> Optional[Dict]:
    """Get specific ADR by ID from Cosmos DB."""
    return await asyncio.to_thread(_get_adr_by_id_sync, adr_id)


def _delete_adr_by_id_sync(adr_id: str) -> bool:
    """Delete specific ADR by ID from Cosmos DB (sync)."""
    container = _get_container()
    try:
        container.delete_item(item=adr_id, partition_key=adr_id)
        return True
    except Exception as e:
        logger.error(f"Error deleting ADR {adr_id}: {e}")
        return False


async def delete_adr_by_id(adr_id: str) -> bool:
    """Delete specific ADR by ID from Cosmos DB."""
    return await asyncio.to_thread(_delete_adr_by_id_sync, adr_id)


def _get_all_patterns_sync() -> List[Dict]:
    """Get all architecture patterns from Cosmos DB (sync)."""
    container = _get_container()
    query = "SELECT * FROM c WHERE c.type = 'pattern' ORDER BY c.name"
    items = list(container.query_items(query=query, enable_cross_partition_query=True))
    return items


async def get_all_patterns() -> List[Dict]:
    """Get all architecture patterns from Cosmos DB."""
    return await asyncio.to_thread(_get_all_patterns_sync)


def _get_tech_stacks_sync() -> List[Dict]:
    """Get all tech stacks from Cosmos DB (sync)."""
    container = _get_container()
    query = "SELECT * FROM c WHERE c.type = 'tech_stack' ORDER BY c.name"
    items = list(container.query_items(query=query, enable_cross_partition_query=True))
    return items


async def get_tech_stacks() -> List[Dict]:
    """Get all tech stacks from Cosmos DB."""
    try:
        return await asyncio.to_thread(_get_tech_stacks_sync)
    except Exception as e:
        logger.exception("Error fetching tech stacks: %s", e)
        raise


def _get_nfr_templates_sync() -> List[Dict]:
    """Get all NFR templates from Cosmos DB (sync)."""
    container = _get_container()
    # No ORDER BY in query - Cosmos DB requires composite index for multi-column sort
    query = "SELECT * FROM c WHERE c.type = 'nfr_template'"
    items = list(container.query_items(query=query, enable_cross_partition_query=True))
    # Sort in Python instead
    items.sort(key=lambda x: (x.get('category', ''), x.get('name', '')))
    return items


async def get_nfr_templates() -> List[Dict]:
    """Get all NFR templates from Cosmos DB."""
    try:
        return await asyncio.to_thread(_get_nfr_templates_sync)
    except Exception as e:
        logger.exception("Error fetching NFR templates: %s", e)
        raise
