import os
import json
import aiosqlite
from pathlib import Path

from app import create_app
from load_azd_env import load_azd_env
from patterns import get_relevant_patterns
from quart import request
from database import save_adr, get_all_adrs, get_adr_by_id
from database import get_all_patterns, get_tech_stacks, get_nfr_templates
from openai import AsyncAzureOpenAI
from config import ADRConfig
from azure.identity.aio import DefaultAzureCredential, get_bearer_token_provider
from prompt_manager import PromptyManager
from auth import create_session, validate_session, delete_session, verify_password
from quart import request, jsonify

# WEBSITE_HOSTNAME is always set by App Service
RUNNING_ON_AZURE = os.getenv("WEBSITE_HOSTNAME") is not None or os.getenv("RUNNING_IN_PRODUCTION") is not None

if not RUNNING_ON_AZURE:
    load_azd_env()

app = create_app()

# Initialize prompt manager
prompt_manager = PromptyManager()

def log_debug(message: str):
    """Log debug message if debug logging is enabled"""
    if ADRConfig.ENABLE_DEBUG_LOGGING:
        print(message)


@app.post("/api/adr/generate-options")
async def generate_options():
    """Generate architecture options based on user context."""
    
    body = await request.get_json()
    
    # Get relevant patterns from database
    patterns = await get_relevant_patterns(
        context=body.get("context", ""),
        problem=body.get("problem", ""),
        tech_stack=body.get("tech_stack", [])
    )
    
    try:
        log_debug("🔍 Loading prompty template...")
        
        # Build prompt with patterns
        patterns_text = "\n\n".join([
            f"**{p['name']}**\n{p['description']}\nBest for: {p['best_for']}"
            for p in patterns[:ADRConfig.NUM_PATTERNS_TO_INCLUDE]
        ])
        
        # Load prompty file
        prompt = prompt_manager.load_prompt("generate_adr.prompty")
        
        # Prepare data for prompt
        prompt_data = {
            "context": body.get('context', 'Not provided'),
            "problem": body.get('problem', 'Not provided'),
            "budget": body.get('budget', 'Not specified'),
            "timeline": body.get('timeline', 'Not specified'),
            "tech_stack": str(body.get('tech_stack', 'Not specified')),
            "nfrs": body.get('nfrs', 'Not specified'),
            "patterns_text": patterns_text,
            "num_options": ADRConfig.NUM_OPTIONS_TO_GENERATE
        }
        
        # Render prompt to messages
        messages = prompt_manager.render_prompt(prompt, prompt_data)
        
        log_debug(f"🔍 Generated {len(messages)} messages from prompty")
        
        # Get endpoint and credentials
        endpoint = ADRConfig.get_openai_endpoint()
        credential = DefaultAzureCredential()
        token_provider = get_bearer_token_provider(
            credential,
            ADRConfig.AZURE_COGNITIVE_SERVICES_SCOPE
        )
        
        # Create OpenAI client
        client = AsyncAzureOpenAI(
            azure_endpoint=endpoint,
            azure_ad_token_provider=token_provider,
            api_version=ADRConfig.AZURE_OPENAI_API_VERSION
        )
        
        log_debug("🔍 Calling Azure OpenAI API...")
        
        response = await client.chat.completions.create(
            model=ADRConfig.AZURE_OPENAI_DEPLOYMENT_NAME,
            messages=messages,
            temperature=ADRConfig.OPENAI_TEMPERATURE,
            max_tokens=ADRConfig.OPENAI_MAX_TOKENS
        )
        
        log_debug("🔍 Got response from OpenAI")
        
        result_text = response.choices[0].message.content
        
        # Parse the JSON response
        if "```json" in result_text:
            result_text = result_text.split("```json")[1].split("```")[0].strip()
        elif "```" in result_text:
            result_text = result_text.split("```")[1].split("```")[0].strip()
        
        options = json.loads(result_text)
        
        if isinstance(options, dict) and "options" in options:
            options = options["options"]
        
        log_debug(f"🔍 Successfully parsed {len(options)} options")
        
        return {
            "options": options,
            "patterns_used": [p["name"] for p in patterns],
            "is_mock": False,
            "message": ADRConfig.SUCCESS_MESSAGE_AI
        }
        
    except Exception as e:
        import traceback
        error_details = traceback.format_exc()
        print(f"❌ Error: {e}")
        print(f"❌ Traceback:\n{error_details}")
        
        return {
            "options": [],
            "error": str(e),
            "error_type": type(e).__name__,
            "patterns_used": [p["name"] for p in patterns],
            "is_mock": True
        }


@app.post("/api/adr/save")
async def save_adr_endpoint():
    """Save ADR to database."""
    body = await request.get_json()
    
    adr_id = await save_adr(
        title=body.get("title"),
        context=body.get("context"),
        problem=body.get("problem"),
        budget=body.get("budget", ""),
        timeline=body.get("timeline", ""),
        tech_stack=body.get("tech_stack", ""),
        nfrs=body.get("nfrs", ""),
        options=body.get("options", [])
    )
    
    return {"success": True, "id": adr_id, "message": "ADR saved successfully!"}

@app.get("/api/adr/list")
async def list_adrs():
    if not require_admin_auth():
        return {"error": "Unauthorized"}, 401    
    """Get all saved ADRs."""
    adrs = await get_all_adrs()
    return {"adrs": adrs}

@app.get("/api/adr/<adr_id>")
async def get_adr(adr_id: str):
    if not require_admin_auth():
        return {"error": "Unauthorized"}, 401

    """Get specific ADR."""
    adr = await get_adr_by_id(adr_id)
    if adr:
        return adr
    return {"error": ADRConfig.ERROR_MESSAGE_ADR_NOT_FOUND}, 404

@app.get("/api/patterns")
async def list_patterns():
    if not require_admin_auth():
        return {"error": "Unauthorized"}, 401    

    """Get all architecture patterns."""
    patterns = await get_all_patterns()
    return {"patterns": patterns}

@app.get("/api/tech-stacks")
async def list_tech_stacks():
    if not require_admin_auth():
        return {"error": "Unauthorized"}, 401
        
    """Get all tech stacks."""
    stacks = await get_tech_stacks()
    return {"tech_stacks": stacks}

@app.get("/api/nfr-templates")
async def list_nfr_templates():
    if not require_admin_auth():
        return {"error": "Unauthorized"}, 401
        
    """Get all NFR templates."""
    nfrs = await get_nfr_templates()
    return {"nfr_templates": nfrs}

@app.post("/api/patterns")
async def add_pattern():
    if not require_admin_auth():
        return {"error": "Unauthorized"}, 401
    
    """Add a new pattern."""
    
    body = await request.get_json()
    
    async with aiosqlite.connect(ADRConfig.DATABASE_NAME) as db:
        await db.execute("""
            INSERT INTO patterns (name, description, pros, cons, best_for, tech_stack, keywords, category, complexity)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            body.get("name"),
            body.get("description"),
            json.dumps(body.get("pros", [])),
            json.dumps(body.get("cons", [])),
            body.get("best_for"),
            json.dumps(body.get("tech_stack", [])),
            json.dumps(body.get("keywords", [])),
            body.get("category"),
            body.get("complexity")
        ))
        await db.commit()
    
    return {"success": True, "message": ADRConfig.SUCCESS_MESSAGE_PATTERN_ADDED}

@app.delete("/api/patterns/<int:pattern_id>")
async def delete_pattern(pattern_id: int):
    if not require_admin_auth():
        return {"error": "Unauthorized"}, 401
    """Delete a pattern."""
    async with aiosqlite.connect(ADRConfig.DATABASE_NAME) as db:
        await db.execute("DELETE FROM patterns WHERE id = ?", (pattern_id,))
        await db.commit()
    
    return {"success": True, "message": ADRConfig.SUCCESS_MESSAGE_PATTERN_DELETED}

@app.put("/api/patterns/<int:pattern_id>")
async def update_pattern(pattern_id: int):
    if not require_admin_auth():
        return {"error": "Unauthorized"}, 401
        
    """Update an existing pattern."""
    body = await request.get_json()
    
    async with aiosqlite.connect(ADRConfig.DATABASE_NAME) as db:
        await db.execute("""
            UPDATE patterns 
            SET name = ?, description = ?, pros = ?, cons = ?, 
                best_for = ?, tech_stack = ?, keywords = ?, 
                category = ?, complexity = ?
            WHERE id = ?
        """, (
            body.get("name"),
            body.get("description"),
            json.dumps(body.get("pros", [])),
            json.dumps(body.get("cons", [])),
            body.get("best_for"),
            json.dumps(body.get("tech_stack", [])),
            json.dumps(body.get("keywords", [])),
            body.get("category"),
            body.get("complexity"),
            pattern_id
        ))
        await db.commit()
    
    return {"success": True, "message": ADRConfig.SUCCESS_MESSAGE_PATTERN_UPDATED}

@app.delete("/api/adr/<adr_id>")
async def delete_adr(adr_id: str):
    if not require_admin_auth():
        return {"error": "Unauthorized"}, 401

    """Delete an ADR."""
    from database import delete_adr_by_id
    success = await delete_adr_by_id(adr_id)
    if success:
        return {"success": True, "message": "ADR deleted successfully!"}
    return {"error": "ADR not found"}, 404

@app.post("/api/auth/login")
async def admin_login():
    """Admin login endpoint."""
    body = await request.get_json()
    password = body.get("password", "")
    
    if verify_password(password):
        token = create_session()
        return {"success": True, "token": token}
    else:
        return {"success": False, "error": "Invalid password"}, 401

@app.post("/api/auth/logout")
async def admin_logout():
    """Admin logout endpoint."""
    auth_header = request.headers.get("Authorization", "")
    token = auth_header.replace("Bearer ", "") if auth_header.startswith("Bearer ") else None
    
    if token:
        delete_session(token)
    
    return {"success": True}

@app.get("/api/auth/check")
async def check_auth():
    """Check if current session is authenticated."""
    auth_header = request.headers.get("Authorization", "")
    token = auth_header.replace("Bearer ", "") if auth_header.startswith("Bearer ") else None
    
    is_valid = validate_session(token)
    return {"authenticated": is_valid}

# Helper function to protect admin routes
def require_admin_auth():
    """Decorator-like function to check admin authentication."""
    auth_header = request.headers.get("Authorization", "")
    token = auth_header.replace("Bearer ", "") if auth_header.startswith("Bearer ") else None
    
    if not validate_session(token):
        return False
    return True