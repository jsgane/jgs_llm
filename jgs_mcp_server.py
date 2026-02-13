import aiofiles
from pathlib import Path
from fastmcp import FastMCP
from fastmcp.resources import FileResource, TextResource, DirectoryResource



#mcp = FastMCP("JGS MCP Server")

mcp = FastMCP(name = "JGS MCP Inst.",
                                instructions=""" 
                                This server provides data analytics tools.
                                Call get_average() to analyze numerical data.
                                """,
                                )

### Creating a tool (post somthing)

#### Tools

@mcp.tool
def greetings(name: str) -> str:
    return f"Hello, {name}!"

# Basic dynamic resource retuning a string
@mcp.resource("resource://greeting")
def get_greetings() -> str:
    """ Povides a simple greeting message."""
    return "Hello from FastMCP Resources!"

### Resources

# resource returning JSON data (dict is auto-serialized)
@mcp.resource("data://config")
def get_config() -> dict:
    """ Provides application configuration as JSON."""
    return {
        "theme": "dark",
        "version": "1.2.0",
        "features": ["tool", "resource"],
    }


# Example of resource specifying metadata
@mcp.resource(
        uri = "data://app-status", # Explicit URI (required)
        name = "ApplicationStatus", # Custom name
        description = "Provides the current status of the application", # Custom description
        mime_type = "application/json", # Explicit MIMI type
        tags = {"monitoring", "status"}, # Categorization tags
        meta = {"version": "2.1", "team":"infrastructure"} # Custom metadata
)
def get_application_status() -> dict:
    """ Internal function description (ignored if description is provided above)."""
    return {"status": "ok", "uptime":1234, "version": mcp.settings.version} # Example usage


# Async resource
@mcp.resource("file:///app/data/important_log.txt", mime_type="text/plain") 
async def read_important_log() -> str:
    """Reads content from a specific log file asynchronously."""
    try:
        async with aiofiles.open("/app/data/important_log.txt", mode = "r") as f:
            content = await f.read()
        return content
    except FileNotFoundError:
        return "Log file not found."

# Pre-defined resources
# 1. Exposing a static file directory
readme_path = Path("./README.md").resolve()
if readme_path.exists():
    # Use a file:// URI scheme
    readme_resource = FileResource(
            uri= f"file://{readme_path.as_posix()}",
            path=readme_path, # Path to the actual file
            name="README File",
            description="The project's README.",
            mime_type="text/markdown",
            tags={"documentation"}
    )
    mcp.add_resource(readme_resource)

# 2. Exposing simple, predifined text
notice_resource = TextResource(
        uri="resource://notice",
        name="Important Notice",
        text="System mainenance scheduled for Sunday.",
        tags={"notification"}
)
mcp.add_resource(notice_resource)

# 3. Using a custom key different from the URI
special_resource = TextResource(
        uri="resource://common-notice",
        name="Special Notice",
        text="This is a special notice with a custom storage key.",
)
mcp.add_resource(special_resource)#, key="resource://custom-key")

# 4. Exposing a dictionary listing
data_dir_path = Path("./app_data").resolve()
if data_dir_path.is_dir():
    data_listing_resource = DirectoryResource(
            uri="resource://data_files",
            path=data_dir_path, # Path to the directory
            name="Data Directory Listing",
            description="Lists files avalaible in the data directory.",
            recursive=False # Set to True to list subdirectories
    )
    mcp.add_resource(data_listing_resource) # Returns JSON list of files
        
### Adding resource templates

# Template URI includes {city} placeholder
@mcp.resource("weather://{city}/current")
def get_weather(city: str) -> dict:
    """Provides weather information for a specific city."""
    # In a real implementation, this would call a weather API
    # Here we're using simplified logic for example purposes
    return {
            "city": city.capitalize(),
            "temperature": 22,
            "condition": "Sunny",
            "unit": "celsius"
    }

# Template with multiple parameters and annotations
@mcp.resource(
        "repos://{owner}/{repo}/info",
        annotations={
            "readOnlyHint": True,
            "idempotentHint": True,
        }
)
def get_repos_info(owner: str, repo: str) -> dict:
    """ Retrieves information about a GitHub repository."""
    # In a real implementation, this would call the GiHub API
    return {
        "owner": owner,
        "name": repo,
        "ful_name": f"{owner}/{repos}",
        "stars": 120,
        "forks": 48
    }
        

### Prompts



if __name__ == "__main__":
    mcp.run()
