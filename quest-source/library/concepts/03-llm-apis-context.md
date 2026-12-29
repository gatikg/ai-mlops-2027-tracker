# 3. LLM APIs, prompting and context engineering

## Calling a model well

- **Messages:** a system prompt (rules and role), then alternating user and assistant turns. The API is usually stateless, so you resend the history.
- **Streaming:** show tokens as they arrive. Total time is the same, but it feels much faster.
- **Structured output:** give a JSON schema and get JSON back. Still validate it with Pydantic, because the shape can be right and the values wrong.
- **Tool (function) calling:** you describe functions. The model returns a name and arguments. **Your code** runs it and sends back the result. The model never runs anything itself.
- **Batch APIs:** cheaper processing when you can wait hours. Use for evals, tagging and back-fills.
- **Local models with Ollama:** run open models on your laptop. Good for learning and private data.
- **LiteLLM or a gateway:** one interface to many providers, with fallbacks and spend limits.

## Cost arithmetic

```
cost = input_tokens × input_price + cached_tokens × cached_price + output_tokens × output_price
```

Worked example with made-up prices of $3 per million input and $15 per million output:
2,000 tokens in and 500 out = $0.006 + $0.0075 = **$0.0135** per request. At 100,000 requests a day that's **$1,350 a day**. Always do this sum in design interviews.

Ways to cut it, roughly in order: send less context, cache the prefix, use a smaller model for easy requests, cap output length, batch what can wait.

## Caching

- **Prompt (prefix) caching:** the provider reuses its work on an identical beginning. Put stable content first (system prompt, tools, documents) and changing content last. A timestamp at the top breaks it.
- **Response caching:** same request, same stored answer.
- **Semantic caching:** similar question, stored answer. Risky: "cancel my order" and "don't cancel my order" can look alike. This is the *semantic cache trap*. Never share cached answers between users with different permissions.

## Prompting that works

1. Say the task, the audience and what "good" looks like.
2. Give context and the reason behind each rule.
3. Show 2 to 5 varied examples (**few-shot**).
4. Separate instructions from data, using tags or headings.
5. Define the output format.
6. Allow "I don't know".
7. Test on real cases and change one thing at a time.

A popular post promoted a six-word prompt framework with a claimed 94% first-try accuracy. The advice is sensible (simple, verifiable, reproducible, narrow, explicit, logical), but no evidence for the number was shown. Measure your own.

- **Chain of thought:** ask the model to work step by step. Reasoning models do this already.
- **Prompt chaining:** split into steps you can check separately.
- **Prompt versioning:** keep prompts in Git, record the version with every request, and release gradually like code (*canary*).

## Context engineering

**Prompt engineering is wording. Context engineering is choosing everything the model sees:** instructions, examples, history, retrieved text, tool descriptions and results.

More isn't better. Extra context costs money, adds delay and distracts.

- **Token budgeting:** give each part a share, such as 10% instructions, 50% documents, 20% history, 20% for the answer.
- **Trimming:** drop old turns and long tool results you no longer need.
- **Compaction:** summarise history when it nears the limit. Keep decisions, open questions and ids.
- **Just-in-time retrieval:** keep a pointer, like a file path, and load the content when needed.
- **Notes files:** the agent writes progress to disk, so it survives a context reset.
- **Isolation:** give a subagent a clean context and take back only its summary.

**Memory types:** short-term (this conversation), working (this task), episodic (what happened before), semantic (facts about the user), procedural (how to do things). Real systems also need **forgetting**: expiry, correction and deletion.

**Build:** a command-line chatbot that streams, shows tokens and cost per turn, and compacts its history at a limit you set.
