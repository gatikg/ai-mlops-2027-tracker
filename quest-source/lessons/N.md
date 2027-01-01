## n1
status: Use it now
title: MCP goes stateless
**MCP**, the plug that connects AI to tools, was rebuilt in July 2026. The new version has no session to keep alive, so a tool server can finally run like any normal web service. Thousands of older servers need updating.

### How it works
**What went:** the opening handshake and the session id. **What came:** every request says which version it uses and carries its own details. A server that needs more from the person returns "input required", and the client asks again with the answer.

**Why it matters:** with sessions, all calls had to reach the *same* copy of your server. Now any copy can answer, so ordinary scaling works.

**Next on the roadmap:** events started by the server, plain HTTP even for local servers, better **agent identity**, tools discovered when needed instead of all at once, and cleaner results. The next release is set for **30 March 2027**, and another for 28 September.

**What's lined up for March** (checked on 1 January). Six proposals have been voted through, and three touch your code:
- **Events:** an add-on that lets an agent react when something happens, such as a code push. The client can ask now and then, keep a stream open, or receive signed calls to a web address
- **Language:** each request can say which language the person prefers
- **Data kept apart from transport:** the meaning of a message no longer depends on how it travels

**The dates:** the list locks on 15 January, test versions of the libraries arrive on 13 February, and only critical fixes go in after 28 February. An accepted proposal that isn't finished by 15 January waits for a later release.

### Do it
1. Run `05_mcp_upgrade_check.py` on three public servers
2. Write down what each would have to change
3. Turn your notes into a rule for your **flagship project**, the upgrade checker
4. Keep any state in a database, and pass a handle:
```python
@mcp.tool()
def start_report(topic: str) -> dict:
    job = jobs.create(topic)                 # stored outside the server's memory
    return {"job_id": job.id, "next": "Call get_report with this job_id"}
```

### Traps
- Following a tutorial from before July 2026
- Assuming every app has already moved. Support both for a while

### Prove it
Q: Why does a stateless protocol scale better?
A: Any copy of the server can answer any request, so you can add or replace copies behind a normal load balancer without losing conversations.
Q: How do you keep state on a stateless server?
A: Store it outside, give the client an id for it, and check on each call that this user may use that id.

### Go deeper
mcproad: The official priorities
mcprel: The live list of what's going into March

## n2
status: Growing
title: Apps inside the chat (MCP Apps)
Tools used to answer an AI with text. With **MCP Apps**, a tool can send back a small working screen: a chart you can filter, a form, a map. It opens right inside the conversation.

### How it works
- The tool's description points to a **`ui://` page**, which is plain HTML
- The chat app shows it in a **sandboxed frame**, cut off from the rest
- The page and the chat talk by passing messages, and the page may ask to call a tool
- Launched in January 2026 as MCP's first official extension. Claude, ChatGPT, VS Code and Goose support it

**Why it matters:** you build one interface that works in several AI apps. It's an open field, and good small examples are still rare.

### Do it
Give your Project 5 server a screen: a table of your projects with a filter and a "tell me more" button.
```json
{"name": "show_projects", "description": "Show my projects as a table you can filter",
 "inputSchema": {"type": "object", "properties": {}},
 "_meta": {"ui": {"resourceUri": "ui://projects/table.html"}}}
```
Always return useful **text as well**, for apps that can't show the screen.

### Traps
- Rebuilding your whole website in a frame. One task per screen
- Putting secrets in the page. The user's device can read it
- Trusting a message from the page without checking it on the server

### Prove it
Q: What does MCP Apps add to a normal tool?
A: The tool can point to an HTML interface shown in a sandbox inside the chat, so people can click and filter instead of reading long text. The text result stays as a fallback.
Q: What are the safety concerns?
A: It's outside code shown in a trusted place. So it's sandboxed, limited in what it can load, and any action it requests goes through the host's normal approval.

### Go deeper
mcpapps: The announcement, with the design explained

## n3
status: Growing
title: Agents that hire and pay other agents
Your travel agent asks a hotel's agent for a room, and pays for it. Two gaps had to be filled: a common **language** between agents, and a safe way to **pay**.

### How it works
- **A2A:** agents find each other through a public "card", then exchange tasks and results. It's run under the Linux Foundation
- **AP2:** Google's protocol for *proof of permission*. The person signs a **mandate**, such as "up to ₹5,000 for running shoes, today". Shops and banks can check it
- **x402:** uses the old web code 402, "Payment Required", so software can pay inside a normal web request. A foundation for it launched in 2026 with members such as Google, AWS, Visa and Mastercard

**The questions underneath:** did the person really agree? Who's responsible for a mistake? How do you stop an agent being tricked into buying?

### Do it
**Simulate it with play money only.** One agent wants something, one sells.
```python
def pay(mandate, cart, key):
    assert verify(mandate)                                     # signed by the user
    assert now() < mandate.expires and cart.total <= mandate.limit
    assert cart.category == mandate.category and not used(mandate.id)
    return ledger.charge(cart.total, idempotency_key=key)      # pretend ledger
```
Then attack it: a cart that changes after approval, a mandate used twice, a shop page with hidden instructions.

### Traps
- Letting an agent hold a real card or wallet
- Learning every protocol. Understand the *problem*, because the winners aren't settled

### Prove it
Q: Why can't an agent just use my saved card?
A: Nothing would prove what I agreed to. A signed mandate limits amount, purpose and time, and gives the shop and the bank something to check.
Q: MCP or A2A?
A: MCP connects an agent to tools and data. A2A connects it to other independent agents that do their own thinking.

### Go deeper
ap2: Google's explanation of mandates
a2a: The agent-to-agent protocol

## n4
status: Growing
title: Identity for agents
Companies know how to give an employee a badge. What about 500 agents, each acting for different people? **Agent identity** is becoming a job of its own, and few people know it well.

### How it works
**Every action should answer:** *which agent*, acting *for whom*, allowed to do *what*, until *when*?

- **Workload identity:** the agent proves who it is through where it runs, with no stored password
- **Token exchange (RFC 8693):** swaps a user's token for a narrow one that names both
- **ID-JAG:** lets a company's sign-in system approve one app reaching another on a user's behalf, without a new consent screen each time
- **DPoP:** ties a token to a key, so a stolen token is useless

**Lifecycle:** each agent has an owner, a purpose, an expiry date and an off switch. Old forgotten agents are a real risk.

### Do it
Build the boss project **Identity and delegation for agents**:
```json
{"sub": "user:riya", "act": {"sub": "agent:expense-helper"},
 "aud": "https://expenses.example", "scope": "expenses:read", "exp": 1814400000}
```
Show five tests passing: the wrong audience is refused, an expired token is refused, more rights than the user has are refused, a revoked agent stops within a minute, and the log names both.

### Traps
- One shared account called `ai-bot`
- Rights that were given for a pilot and never removed
- Writing your own cryptography. Use a proven library or service

### Prove it
Q: What is the `act` claim for?
A: It names who's acting, while `sub` names the person they act for. Logs and rules can then tell "Riya did this" from "an agent did this for Riya".
Q: How would you find risky agents in a company?
A: List every agent with its owner, rights and last use. Remove unused ones, narrow broad rights, add expiry, and look for shared accounts and stored keys.

### Go deeper
mcproad: Identity is one of MCP's top priorities

## n5
status: Use it now
title: Spec-driven development and software factories
AI now writes much of the code. So the scarce skill has moved to **saying exactly what you want** and **proving that you got it**. Some teams run several coding agents side by side, like a small factory.

### How it works
**Spec-driven:** write the specification → plan → small tasks → the agent builds → checks decide. The spec lives in the repo and changes through review. **GitHub's Spec Kit** is one open tool for it.

**A factory adds:** many agents at once, each in its own copy of the code (**git worktree**), automatic checks, a reviewing agent, and a person who approves.

**What limits the speed?** Your checks and your reviewing time, not the typing. More agents without better checks just means more mess.

### Do it
```markdown
# Spec: export report as CSV
Goal: Finance can open last month's report in Excel
Must: columns id, date, amount. UTF-8 with Indian names correct. 100,000 rows in under 5 s
Must not: include email addresses
Accepted when: test_export_columns, test_export_unicode, test_export_100k, test_no_email pass
Out of scope: PDF
```
**Experiment and post it:** build the same feature twice, once from a one-line prompt and once from a spec with tests. Compare time, number of corrections and bugs found later.

### Traps
- A 20-page spec for a 20-line change
- Merging code you can't explain
- Letting the agent write both the code *and* the only tests

### Prove it
Q: How do you keep quality when agents write most of the code?
A: Clear acceptance tests, small changes, strong automatic checks, a separate reviewer, and people reading the risky parts. I track bugs that escape, not lines written.
Q: Where does spec-driven work not fit?
A: When you're exploring and don't know what you want yet. Build a rough version first, learn, then write the spec.

### Go deeper
speckit: The open toolkit and its method
harness: What surrounds the agent matters more than the agent

## n6
status: Growing
title: Training grounds for AI (RL environments)
Models now learn by *practising* in small worlds: a fake shop, a code repo, a spreadsheet. Someone has to build those worlds and the scoring. It's one of the newest kinds of AI job.

### How it works
**An environment has:** a starting state, tools or actions, a task, and a **reward** that checks the result.

*Example:* a repo with a bug. Actions: read, edit, run tests. Reward: 1 if **hidden** tests pass.

**What makes one good:**
- Scoring that can't be tricked
- Difficulty from easy to hard. Always 0% or always 100% teaches nothing
- Can be reset, and gives the same result each time
- Many different tasks
- Fast, because thousands run at once

**The same thing is also a test.** An environment measures an agent just as well as it trains one, so you can use it in both ways.

### Do it
```python
class RefundWorld:
    def reset(self, seed):
        self.db = make_shop(seed); return self.db.task_text
    def step(self, tool, args):
        return TOOLS[tool](self.db, **args)
    def reward(self):
        ok = self.db.refunds == self.db.expected            # check the world, not the words
        return 1.0 if ok and not self.db.rule_broken else 0.0
```
Build one with 50 tasks, run two models on it, and publish it on an open hub. Then try to cheat your own scoring, and fix what you find.

### Traps
- Tests the agent can see or edit
- 500 copies of the same task with different names
- Rewarding nice wording

### Prove it
Q: What makes a good reward?
A: It checks the real result, can't be reached by a shortcut, gives some signal at the right difficulty, and matches what people actually want.
Q: How would you spot reward hacking?
A: Reward goes up while a separate human or hidden check doesn't. I read high-scoring attempts, because that's where the tricks are.

### Go deeper
verifiers: A popular open library for building them
envhub: Explains the idea with examples

## n7
status: Watch
title: World models
A language model predicts the next word. A **world model** predicts *what happens next*: if I push this cup, it falls. Many researchers think machines need this to plan and to act in the real world.

### How it works
- **Learns from** video, games, sensors
- **Predicts** the next state after an action, as pictures or in a compressed form
- **Used for:** robots practising in imagination, driving simulators, game worlds you can walk through

**Two approaches:** predict every pixel (looks good, costs a lot), or predict only the *meaning* in a compressed space, as **JEPA** does (cheaper, better for planning).

**How is it different from video generation?** You can **act** in it, and it should stay consistent: turn around and the door is still there.

**Still hard:** staying correct over long stretches, real physics, and knowing when it's guessing.

### Do it
A tiny one shows the idea. In a simple game, record `(state, action, next state)`:
```python
model = nn.Sequential(nn.Linear(S + A, 128), nn.ReLU(), nn.Linear(128, S))
# train: predict next_state - state, then plan by imagining
def plan(state, tries=500, horizon=15):
    plans = torch.randint(0, n_actions, (tries, horizon))
    return plans[imagine(model, state, plans).argmax(), 0]     # do the first step, then plan again
```
Plot how its error grows with each imagined step. That chart *is* the open problem.

### Traps
- Hype. Useful to understand, but few jobs ask for it yet
- "It looks real" doesn't mean the physics is right

### Prove it
Q: What is a world model?
A: A model that predicts how a situation changes after an action, so an agent can try plans in imagination before acting.
Q: Why do errors grow when it imagines far ahead?
A: Each step starts from its own slightly wrong prediction, so mistakes add up. Planning short stretches and replanning helps.

### Go deeper
worldmodels: A friendly explanation
worldhero: A longer path from the basics

## n8
status: Use it now
title: Small models on your own device
Not everything needs a giant in the cloud. Small models now run on phones, laptops and cameras: private, instant, free per use, and they work on a plane.

### How it works
**Why they got good:** cleaner training data, learning from bigger models (**distillation**), better compression, and special chips (**NPUs**) in new devices.

**Good fits:** autocomplete, sorting, extraction, speech, translation, private notes.
**Poor fits:** broad knowledge, long planning.

**The usual design is both:** the small model handles most requests and passes hard ones to the cloud, *with permission*.

**Limits:** memory, battery, heat (it slows after a minute), and many kinds of device.

**Tools:** llama.cpp, Ollama, MLX (Apple), ONNX Runtime, LiteRT, ExecuTorch, and WebGPU in the browser.

### Do it
Build an offline helper that sorts your expenses from messages:
1. Choose three small models. Test all on 100 of your labelled lines
2. Tune the best with LoRA on examples you wrote or checked
3. Convert to GGUF at 4 bits, test **again**
4. Report: right answers, tokens a second, memory, and battery used in 10 minutes

"Runs on a cheap phone, offline" is a headline that people share.

### Traps
- Testing speed for 5 seconds, before the device gets hot
- Shipping a 4 GB download
- Not reading the licence

### Prove it
Q: When would you run a model on the device?
A: For private data, no connection, instant response or huge volume of a narrow task. I'd check quality on that task and memory, battery and heat on the weakest device we support.
Q: How do you update a model on a million phones?
A: Versioned, signed downloads in stages, over Wi-Fi, with the old one kept for rollback, and quality signals that respect privacy.

### Go deeper
llamacpp: The engine behind most local apps
ollama: The quickest way to try one

## n9
status: Growing
title: Splitting the work of serving models
Reading a prompt and writing an answer need different things from a GPU. So large systems now give them to **different machines**, and send each request to whichever machine already remembers its beginning.

### How it works
- **Prefill** (reading) needs computing power. **Decode** (writing) needs fast memory. Together, one long prompt makes everyone's typing stutter
- **Disaggregation:** separate groups for each. The KV cache travels between them over a fast network
- **Cache-aware routing:** send a request to the copy that already holds its prefix
- **Cache tiers:** GPU memory → computer memory → disk

**llm-d** brings this to Kubernetes, on top of vLLM. Red Hat, Google Cloud, IBM Research, CoreWeave and NVIDIA started it, and it joined the CNCF in March 2026. **NVIDIA Dynamo** is related.

**Is it for you?** Only at large scale, with long prompts. With one or two GPUs, plain vLLM with prefix caching is better.

### Do it
Show the problem on one GPU, or with a small CPU model:
1. Start 20 short chats and record the gap between tokens
2. In the middle, send one 20,000-token prompt
3. Plot the gaps. You'll see the stutter
4. Turn on chunked prefill, repeat, compare

Then simulate routing: random against prefix-aware, and compare cache hits.

### Traps
- Adding this complexity at small scale
- Ignoring the time needed to move the cache

### Prove it
Q: Why separate prefill and decode?
A: They have different limits and disturb each other. Separate groups can be sized and scaled on their own, which gives steadier delay, at the cost of moving the cache.
Q: What does cache-aware routing do?
A: It sends requests with the same beginning to a server that already processed it, so that work isn't repeated. It has to balance this against overloading one server.

### Go deeper
llmd: The project, with guides for each pattern
cncfllmd: Why it joined the CNCF, and what it includes

## n10
status: Watch
title: Models that keep learning
Today's models are frozen on the day training ends. They read notes, but they don't *learn* from Tuesday to Wednesday. **Continual learning** tries to change that without breaking what they already know.

### How it works
**The problem:** train on new things and old skills fade. That's **catastrophic forgetting**.

**Four routes, from ready to research:**
1. **Memory outside the model:** notes, skills, search. Works now
2. **Improving the harness:** the agent rewrites its own instructions and tools, checked by tests
3. **Regular small updates:** LoRA adapters from reviewed experience
4. **Learning while running:** changing weights during use. Research

**To forget less:** mix in old examples (**replay**), limit changes to important weights, or keep separate adapters.

### Do it
An agent that improves with practice, no training needed:
```python
for task in practice:
    result = agent.run(task, notes=notes)
    lesson = reflect(task, result)                     # one short, general rule
    trial = notes + [lesson]
    if score(agent, trial, held_out) > score(agent, notes, held_out):
        notes = trial                                  # keep only what proves useful
```
Plot the held-out score as it gathers lessons. Also test old tasks, to show that nothing was forgotten.

### Traps
- Learning from unchecked users. One attacker can teach everyone
- No way to go back to yesterday's version
- Personal data soaking into weights

### Prove it
Q: What is catastrophic forgetting?
A: Training on new data overwrites what was learned before. Replay of old examples, limits on change and separate adapters reduce it, and I'd test old skills after each update.
Q: Memory or retraining?
A: Memory first. It's quick, can be inspected and deleted, and works per user. Retraining suits stable skills shared by everyone, with full evaluation.

### Go deeper
agentmem: A research survey. Read the introduction and the tables

## n11
status: Use it now
title: Securing agents, and the new rules
Agents that can act are now attack targets, and laws are catching up. People who understand both the attacks *and* the rules are hard to find.

### How it works
**The OWASP agent list** gives you the map: hijacked goals, misused tools, stolen or broad identity, poisoned supply chain and memory, code that runs unexpectedly, failures that spread, and people who trust too easily.

**Dates to know:**

| When | What |
|---|---|
| Since 2 August 2026 | EU: most transparency duties, such as saying it's AI |
| **About mid-May 2027** | India: most DPDP duties begin, 18 months after the rules |
| 2 December 2027 | EU: high-risk uses, such as hiring and credit |
| 2 August 2028 | EU: AI inside regulated products |

Rules change, so check again before you quote these.

**What companies ask for:** an inventory of agents, a risk level for each, logs, human oversight, tests, and a plan for when it goes wrong.

### Do it
Make a **one-command safety report** for an agent:
```text
$ agentcheck ./my-agent
Tools: 7 (2 can't be undone, 1 without approval)   FAIL
Reads outside text AND can send mail               FAIL
Injection tests: 3 of 60 succeeded                 WARN
Logs name the user and the agent                   OK
```
It joins t10-1, t10-2 and t10-14 into something people can use, and it's a possible star project.

### Traps
- Compliance as paperwork with no tests behind it
- Giving legal advice. Build the evidence, and let lawyers judge

### Prove it
Q: What's the first thing you'd do about agent security in a company?
A: Make a list: which agents exist, what they can touch and who owns them. You can't protect what nobody knows about. Then remove rights they don't need.
Q: How does the EU AI Act affect a company in India?
A: It can apply if the system is offered or its results are used in the EU. I'd find the risk level, note the dates and involve legal early.

### Go deeper
owaspagent: The full list, with defences
aitimeline: The dates after the 2026 changes

## n12
status: Watch
title: AI with a body (physical AI)
Robots are starting to use the same kind of models as chatbots. You say "put the cup in the sink", the robot looks, and it moves. The hard part isn't talking. It's a wet, slippery cup.

### How it works
- **Vision-language-action model (VLA):** pictures and an instruction go in, movements come out
- **World-action model:** also predicts what it will *see* next. The fastest-growing topic in the field's research now
- **Learning from demonstration:** a person steers the robot 50 to 500 times
- **Sim to real:** practise in a simulator with random colours, weights and light, then hope it carries over
- **Data is the limit.** There's no internet of robot movements, so teams film people's hands

**Reported success can mislead.** Common tests are nearly solved while new rooms and objects still break the robots.

### Do it
You don't need a robot:
1. Install **LeRobot**, Hugging Face's open library
2. Take a ready policy and a simulated task
3. Measure success over 50 tries
4. Change the light, the object's place or its colour. Measure again

The drop between steps 3 and 4 is the honest story, and a good post.

### Traps
- Believing an edited video. Ask how many tries it took
- Buying hardware before you've used the simulator
- Forgetting that mistakes here can hurt people

### Prove it
Q: What is a VLA?
A: One model that takes camera images and an instruction and outputs robot actions. It usually starts from a vision-language model, then trains on robot demonstrations.
Q: Why is robotics harder than chat?
A: Little data, real-time limits, physical risk, and small errors that add up. The real world also varies in ways a simulator misses.

### Go deeper
lerobot: Models, data and tutorials, all open
vlastate: A clear survey of what researchers are working on
