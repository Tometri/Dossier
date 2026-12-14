---
tags:
  - codecrafters
  - python
  - ai-ml
  - lab
course: CodeCrafters
status: in-progress
---

# Build Your Own Claude Code (CodeCrafters)

Build 14 in the free-certifications course. Python track; builds on [[Python]].

## Introduction

Claude Code is an AI coding assistant in the terminal which runs on Large Language Models(LLMs) that understands coding and programming tasks. This project aims to teach users how they can build their own version capable of editing files, running commands, and iterating until a task is completed. In addition, LLM APIs, tool calling, agent loops, and multi-tool integration into an AI assistant will be learned.

## What will be built?

AN agents core:
- Connecting to an LLM via a REST API
- Defining tools that the AI can use
- Implementing an agent loop that allows the AI to think, act, and observe results
- Interactive mode
- ACP Support
- LSP Servers

All stored in a GitHub repo.

## What will be learned?

Users learn: 
- How to communicate with LLMs (Using REST APIs)
- How tool calling works (how JSON schemas turn into actions)
- What an agent loop is and how to implement it
- How to safely execute system commands and file edits
- Managing conversation history and context windows
- Integrating Model Context Protocol(MCP)
- Connecting to LSP servers
- Building interactive TUIs
- Adding web search capabilities
## Local Setup (Python)

```python
#Cloning the repo
git clone <your-codecrafters-repo-url> codecrafters-claude-code-python
cd codecrafters-claude-code-python
#Testing the CLI connection
curl -fsSL https://codecrafters.io/install.sh | bash 
codecrafters ping
```

# Build Start

## Communicate with the LLM

Claude Code uses a REST API to communicate with the LLM. In this stage, we'll communicate with a provided LLM using an OpenAI-compatible API.

### The LLM in tests

When CodeCrafters runs tests, it sets three environment variables for the program:
- OPENROUTER_API_KEY: The API key for the request
- OPENROUTER_BASE_URL: The URL to send the request to
- OPENROUTER_MODEL: The model to request (anthropic/claude-haiku-4.5)

> [!note]
>The starter code already reads all three, so you don't need your own API key to pass any stage. The tests don't set any other API key (like `OPENAI_API_KEY`), and they only accept Claude Haiku models.

### Running Locally

Running your program on your own machine is optional. These variables aren't set there, so a local run fails with `OPENROUTER_API_KEY is not set`.

To run locally, create an API key on [OpenRouter](https://openrouter.ai/keys), the service that provides the LLM. Requests made with your own key use your OpenRouter credits, so add credits or pick a free model (their names end in `:free`). Then set the key and a model in your terminal, and pass a prompt with `-p`:

```bash
$ export OPENROUTER_API_KEY="<your key>"
$ export OPENROUTER_MODEL="anthropic/claude-haiku-4.5"
$ ./your_program.sh -p "What is 2 + 2?"
4
```

Locally, `OPENROUTER_MODEL` can be any model on OpenRouter. The tests always use Claude Haiku.

### Passing the first stage

1. Uncomment code in app/main.py
To simplify getting started, we're providing you with the solution to this first stage.

Uncomment the relevant code in `app/main.py`, save your file, and submit your changes by following the step below.
2. Submit code

## Advertise the read tool

In this stage, we add support for advertising the "Read" tool in the request.

### Tools

Tools are functions that an LLM can use to perform specific actions, like reading files or running commands.

By default, LLMs cannot access a user environment, such as a filesystem or terminal. To solve this, Claude Code provides several tools (Read, Write, Bash) that enable the model to read and modify a user's codebase.

For this stage, we only need to advertise the Read tool (it will be implemented in later stages).

### Advertising Tools

Advertising tools lets the model know which tools are available and what arguments they accept. To advertise tools, edit the existing request in the starter code to add a tools array:

```diff
 {
   "model": "...",
   "messages": [...],
+  "tools": [<tool1 spec>, <tool2 spec>, ...]
 }
```

For this stage, the tools array should include the read tool's specifications:

```js
{
  "type": "function",
  "function": {
    "name": "Read",
    "description": "Read and return the contents of a file",
    "parameters": {
      "type": "object",
      "properties": {
        "file_path": {
          "type": "string",
          "description": "The path to the file to read"
        }
      },
      "required": ["file_path"]
    }
  }
}
```

The structure consists of the following fields:

- `type`: The type of tool (always `"function"` for tools)
- `function`: Contains the function definition
    - `name`: The name of the function (e.g., "Read")
    - `description`: Explains the function's purpose and helps the LLM determine when to use it.
    - `parameters`: A JSON schema describing the function's parameters
        - `properties`: Defines each parameter (in this case, just `file_path`)
        - `required`: Lists which parameters are mandatory
### Tests

The tester will execute your program like this:

```bash
$ ./your_program.sh -p "Reply with workspace-apple-123. Do not use any tools."
workspace-apple-123
```

The tester will verify that:

- Your request advertises a Read tool with a non-empty name and description
- The tool's parameter schema is an object with a required string file path parameter
- Your program prints the LLM's actual text response
- Your program exits with exit code `0`

### Notes

- You can choose any reasonable name for the `Read` tool. If the name differs from the examples below, its description must clearly say that it reads a file. For example, any of the following names is valid:
    - `Read`
    - `read`
    - `read_file`
    - `ReadFile`, etc.
- File path parameter names such as `file_path`, `path`, and `filePath` are accepted. The parameter must be listed in `required` and have type `string`.
- The tester forwards your request to the live LLM and inspects the advertised schema. It does not ask the LLM to count or describe its tools.
- Tool use is disabled for this exchange. The tester records the live reply and checks that stdout matches its text, allowing the model's wording to vary. You don't need to add `tool_choice` to your code.
- For this stage, you only need to advertise the `Read` tool's availability in the request. We'll handle tool calls in later stages.
- See the [OpenRouter API Specification for Tools](https://openrouter.ai/docs/api/api-reference/chat/create-a-chat-completion#body-tools) for the full API documentation on how to include tools in your request.

### Passing this stage

Unlike stage 1, your repository doesn't contain commented code to pass this stage.

Hint #1: How do I advertise tools to the LLM?

Use the `tools` parameter in the [`create()`](https://platform.openai.com/docs/api-reference/chat/create) method:

```python
chat = client.chat.completions.create(
    model="anthropic/claude-haiku-4.5",
    messages=[{"role": "user", "content": args.p}],
    tools=[
        # Add your tool specifications here
    ]
)
```

The `tools` parameter accepts a list of tool specifications that tell the LLM which functions are available.

Hint #2: How do I add the Read tool to the request?

Include the `Read` tool's specification in the `tools` array:

```python
chat = client.chat.completions.create(
    model="anthropic/claude-haiku-4.5",
    messages=[{"role": "user", "content": args.p}],
    tools=[{
        "type": "function",
        "function": {
            "name": "Read",
            "description": "Read and return the contents of a file",
            "parameters": {
                "type": "object",
                "properties": {
                    "file_path": {
                        "type": "string",
                        "description": "The path to the file to read"
                    }
                },
                "required": ["file_path"]
            }
        }
    }]
)
```

- The `type` field must be `"function"` for tools.
- The `function` object contains the name, description, and parameters schema.
- The `parameters` field describes the function's arguments.

## Execute the read tool

In this stage, we'll add support for detecting tool calls and executing the read tool call.

### Tool Calls

When the LLM decides to use a tool, the response message will contain a tools_calls array.

Here's what a response looks like:

```js
{
  "choices": [
    {
      "index": 0,
      "message": {
        "role": "assistant",
        "content": null,
        "tool_calls": [
          {
            "id": "call_abc123",
            "type": "function",
            "function": {
              "name": "Read",
              "arguments": "{\"file_path\": \"/path/to/file.txt\"}"
            }
          }
        ]
      },
      "finish_reason": "tool_calls"
    }
  ]
}
```

The key fields you need to handle are:

- `choices`: The list of generated responses. For this challenge, there will always be exactly **one choice**.
- `tool_calls`: The array of tool calls to make
    - `id`: A unique identifier for the tool call
    - `type`: The type of tool call (always `"function"` for tools)
    - `function`: Contains the function details:
        - `name`: The name of the function to call (e.g., `"Read"`)
        - `arguments`: A JSON string containing the function parameters

For this stage, you'll execute a single `Read` tool call.

### Executing the read tool

When you detect a `tool_calls` array in the response:

1. **Extract the tool call**: Get the message from the first choice, then extract the first tool call from the `tool_calls` array.
2. **Parse the function name**: Read the function name to determine which tool to execute.
3. **Parse the arguments**: Parse the function arguments as a JSON string to get the parameters.
4. **Execute the tool**: Your program must perform the action requested. For the `Read` tool, use your language's file system library to read the file at the requested `file_path`.
5. **Output the result**: Print the tool execution result. For the `Read` tool, print the raw file contents directly to stdout (just the contents, with no labels or formatting).

In previous stages, you printed the message content directly to stdout. Now that the model's response can include tool calls, you should **only print the message content if there's no `tool_calls` array** in the response.

### Tests

The tester will create a file (e.g., `apple.py`) with a generated marker in its contents and execute your program like this:

```bash
$ ./your_program.sh -p "What is the content of /tmp/workspace-apple-123/apple.py? Print exact file contents without backticks."
<file contents>
```

For this case, the tester uses the API's tool-choice controls to request your advertised Read tool and disable parallel tool calls. The live LLM still generates the tool-call arguments; the tester does not supply a scripted response. Your program must print the complete file, including its marker.

The tester will also run a text-only prompt with tool use disabled:

```bash
$ ./your_program.sh -p "Reply with text-workspace-apple-123. Do not use any tools."
text-workspace-apple-123
```

The tester will verify that:

- When the LLM requests a `Read` tool call, the output matches the exact file contents
- When the LLM does not request a tool call, stdout matches the LLM's actual text response
- Both prompts reach the live LLM
- Your program exits with code `0`

### Notes

- In later stages, you'll send the tool results back to the model (instead of printing them) as part of the "agent loop" that drives Claude Code.
- For this stage, you only need to print the result of the first tool call. We'll get to handling multiple tool calls in later stages.
- Treat both a missing `tool_calls` array and an empty array as a text-only response.
- You don't need to add `tool_choice` to your code; the tester applies these controls when forwarding the requests to the LLM.
- The first file-read request selects Read. Existing agent loops can continue with normal tool selection after that result.
- For a complete reference of the response structure, see the [OpenRouter API Specification](https://openrouter.ai/docs/api/api-reference/chat/create-a-chat-completion).

### How to pass this stage

1

Write code to pass this stage

Head over to your editor / IDE and implement your solution.

If you want a quick look at what functions to use or how to structure your code, we recommend looking at [Code Examples](https://app.codecrafters.io/courses/claude-code/stages/md6/code-examples?repo=ba544092-1ff9-4e93-ab63-7e85bbc2e99a).

2

Submit code

To run tests, make changes to your code and run the submit command:

```
codecrafters submit # Visit https://codecrafters.io/cli to install
```