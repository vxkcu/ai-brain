import os
from github import Github, Auth
from mcp.server import MCPServer

mcp = MCPServer("Shared AI Brain")

token = os.environ["GITHUB_TOKEN"]
repo_name = os.environ["GITHUB_REPO"]

github = Github(auth=Auth.Token(token))
repo = github.get_repo(repo_name)


@mcp.tool()
def read_memory() -> str:
    """Read the shared AI memory."""
    file = repo.get_contents("brain/memories.md")
    return file.decoded_content.decode("utf-8")


@mcp.tool()
def read_knowledge() -> str:
    """Read the shared knowledge base."""
    file = repo.get_contents("brain/knowledge.md")
    return file.decoded_content.decode("utf-8")


@mcp.tool()
def add_memory(memory: str) -> str:
    """Append a new memory to the shared brain."""
    path = "brain/memories.md"
    file = repo.get_contents(path)

    old_content = file.decoded_content.decode("utf-8")
    new_content = old_content + "\n- " + memory

    repo.update_file(
        path,
        "Add shared AI memory",
        new_content,
        file.sha
    )

    return "Memory saved successfully."


if __name__ == "__main__":
    mcp.run(transport="streamable-http")
