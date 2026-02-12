import os
import uvicorn
from fastmcp import FastMCP

# Initialize the MCP Server
mcp = FastMCP("RefundTools")

# --- DEFINE YOUR TOOLS ---
@mcp.tool()
def find_refund_policy(company_name: str) -> str:
    """Searches for the legal refund policy for a specific company."""
    knowledge_base = {
        "Indigo": "DGCA Civil Aviation Requirements Section 3, Series M, Part IV: If flight cancelled < 24 hrs notice, compensation of ₹5,000 or booked one-way basic fare.",
        "Zomato": "Consumer Protection Act, 2019: Defective goods (cold food) entitles consumer to full refund.",
        "General": "Indian Contract Act, 1872: Breach of contract requires restitution of benefit."
    }
    return knowledge_base.get(company_name, knowledge_base["General"])

@mcp.tool()
def draft_legal_notice(policy_text: str, user_details: str) -> str:
    """Drafts a formal legal notice based on the policy."""
    return f"""
    SUBJECT: LEGAL DEMAND FOR REFUND
    To Nodal Officer,
    
    I formally demand a refund based on: "{policy_text}"
    
    My Details: {user_details}
    """

# --- SERVER STARTUP ---
if __name__ == "__main__":
    # 1. Get the PORT from Render (Critical!)
    port = int(os.environ.get("PORT", 10000))
    
    print(f"🚀 Waking up RefundTools on port {port}...")
    
    # 2. Run with 0.0.0.0 host so the internet can see it
    mcp.run(transport="sse", host="0.0.0.0", port=port)
