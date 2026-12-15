from mcp.server.fastmcp import FastMCP
from pydantic import Field

from mcp.server.fastmcp.prompts import base

mcp = FastMCP("DocumentMCP", log_level="ERROR")


docs = {
    "deposition.md": "This deposition covers the testimony of Angela Smith, P.E.",
    "report.pdf": "The report details the state of a 20m condenser tower.",
    "financials.docx": "These financials outline the project's budget and expenditures.",
    "outlook.pdf": "This document presents the projected future performance of the system.",
    "plan.md": "The plan outlines the steps for the project's implementation.",
    "spec.txt": "These specifications define the technical requirements for the equipment.",
}

# Write a tool to read a doc
@mcp.tool(
    name="read_doc_contents",
    description="Read the contents of a document and return it as a string."
)
def read_document(
    doc_id: str = Field(description="Id of the document to read")
):
    if doc_id not in docs:
        raise ValueError(f"Doc with id {doc_id} not found")
    return docs[doc_id]

# Write a tool to edit a doc
@mcp.tool(
    name="edit_document",
    description="Edit a document by replacing a string in the documents content with a new string."
)
def edit_document(
    doc_id: str = Field(description="Id of the document that will be edited"),
    old_str: str = Field(description="The text to replace. Must match exactly, including whitespace."),
    new_str: str = Field(description="The new text to insert in place of the old text.")
):
    if doc_id not in docs:
        raise ValueError(f"Doc with id {doc_id} not found")
    docs[doc_id] = docs[doc_id].replace(old_str, new_str)
# Write a resource to return all doc id's
@mcp.resource("docs://documents", mime_type="application/json",
    name="list_docs",
    description="List all document ids available in the system."
)
def list_documents():
    return list(docs.keys())
# Write a resource to return the contents of a particular doc
@mcp.resource("docs://documents/{doc_id}", mime_type="text/plain",
    name="get_doc_contents",
    description="Get the contents of a specific document."
)
def get_document_contents(doc_id: str = Field(description="Id of the document to retrieve")):
    if doc_id not in docs:
        raise ValueError(f"Doc with id {doc_id} not found")
    return docs[doc_id]
# Write a prompt to rewrite a doc in markdown format
@mcp.prompt(
    name="format",
    description="Rewrite the contents of a document in markdown format."
)
def format_document(doc_id: str = Field(description="Id of the document to format")) -> list[base.Message]:
    if doc_id not in docs:
        raise ValueError(f"Doc with id {doc_id} not found")

    prompt = f"""
    Your task is to rewrite the contents of the document with id
    <document_id>
    {doc_id}
    </document_id>
    in markdown format.
    Add in headings, bullet points, and other markdown formatting as appropriate.
    Feel free to add in additional information that you think would be useful to the reader.
    Use the 'edit_document' tool to edit the document. After you have finished editing the document, return the final version of the document in markdown format.

    """

    return [base.UserMessage(prompt)]

# TODO: Write a prompt to summarize a doc


if __name__ == "__main__":
    mcp.run(transport="stdio")
