import pytest
import sys
import os

# Ensure backend is in path
sys.path.append(os.path.join(os.getcwd(), "backend"))

from agents.coordinator import create_coordinator_agent
from agents.creator_agent import create_creator_agent

@pytest.mark.asyncio
async def test_creator_agent_instantiation():
    """Test that Creator Agent is instantiated correctly with tools."""
    print("\n1. Testing Creator Agent...")
    creator = create_creator_agent(use_search=True)
    
    assert creator is not None
    assert hasattr(creator, "name")
    assert hasattr(creator, "tools")
    
    tool_names = [t.name for t in creator.tools]
    print(f"Creator Agent Tools: {tool_names}")
    
    assert "google_search" in tool_names, "Creator Agent missing google_search tool."

@pytest.mark.asyncio
async def test_coordinator_agent_instantiation():
    """Test that Coordinator Agent is instantiated correctly."""
    print("\n2. Testing Coordinator Agent...")
    coordinator = create_coordinator_agent()
    
    assert coordinator is not None
    assert hasattr(coordinator, "name")
    # Additional checks can be added here as the agent evolves
    print(f"Coordinator Agent initialized: {coordinator.name}")
