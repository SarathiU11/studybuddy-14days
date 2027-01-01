# Day 12 – Introduction to n8n

**Date:** 01/01/2027

## Objective

Learn n8n, a visual workflow automation platform, and build an AI-powered workflow that fetches Wikipedia information and generates beginner-friendly study points using an LLM.

## What I learned

### 1. What is n8n?

n8n is a workflow automation platform that connects different applications and services using nodes.

It allows us to build automation and AI workflows visually without writing all the integration code manually.

### 2. Triggers vs Action Nodes

- **Trigger nodes:** Start a workflow.
- **Action nodes:** Perform operations after the workflow starts.

Examples:
- Manual Trigger
- Schedule Trigger
- Webhook
- HTTP Request

### 3. JSON Data Flow

n8n passes data between nodes as JSON items.

For example:

```json
{
  "title": "Transformer (deep learning)",
  "extract": "The Transformer is a deep learning architecture..."
}
```

Each node can access the data received from the previous node.

### 4. Expressions

Expressions help access and transform data dynamically.

Examples:

```javascript
{{ $json.title }}
{{ $json.extract.slice(0, 800) }}
{{ ($json.extract || '').slice(0, 800) }}
```

- `$json.title` retrieves the title.
- `$json.extract` retrieves the article summary.
- `.slice(0, 800)` limits the text to 800 characters.

## Practical Implementation

Built a four-node workflow:

1. **Manual Trigger:** Starts the workflow when executed manually.
2. **HTTP Request:** Fetches a Wikipedia article summary through its public REST API.
3. **Edit Fields:** Extracts the title and summary using expressions.
4. **Basic LLM Chain:** Sends the extracted information to an LLM to generate three beginner-friendly bullet points.

### LLM Integration

Connected Groq Chat Model to Basic LLM Chain.

Used the model:

`openai/gpt-oss-20b`

Had to replace the retired `llama3-8b-8192` model with a supported model.

## Workflow Result

- Successfully fetched Wikipedia information.
- Extracted the required JSON fields.
- Passed the content to the LLM.
- Generated three study points.
- Successfully executed the workflow with green status indicators.

## Python vs n8n

In Python, I build prompt chains using code and LangChain expressions.

In n8n, I connect nodes visually and configure prompts, integrations and data flow through a graphical interface.

Both approaches can build AI workflows, but n8n makes application integration more visual.

## Files

- `n8n/day12-intro-workflow.json`
- `daily/day12.md`

## Key Takeaway

Today I learned how visual automation works and how APIs, JSON data, expressions and LLMs can be connected to build practical AI workflows without writing every integration manually.

**Day 12 completed – Introduction to n8n.**