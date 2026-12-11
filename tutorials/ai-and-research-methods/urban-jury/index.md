# The Contested Public Space

*Building a Multi-Agent Urban Research Laboratory*

[RC15 Resources](https://github.com/PervasiveUrbanism/RC15-Resources/blob/main/README.md) · [AI and research methods](https://github.com/PervasiveUrbanism/RC15-Resources/blob/main/tutorials/ai-and-research-methods/README.md)

**Level:** Beginner to intermediate  
**Software:** [Codex](https://openai.com/codex/), Python, [LiteLLM](https://docs.litellm.ai/docs/python_sdk), [Gradio](https://www.gradio.app/docs)  
**Case study:** Tempelhofer Feld, Berlin  
**Objective:** Design an **AI-driven autonomous multi-agent research system**, learn how it works and critically evaluate its arguments and evidence.  
**Verification status (14 November 2026):** Untested. The maintainer corrected the previous status: the Urban Jury / Multi-Agent Research Laboratory has not yet been run end to end. The workflow and generated application require a practical test before they can be described as verified.

> **Build a computational tool, then learn how to question what that tool produces.** The Urban Jury is a research and ideas machine, not an automated architectural designer, a planning authority or a substitute for public participation.

## Before you begin

We will build the application with **Codex**, an AI coding agent that can discuss a strategy, edit Python files and help us test the result. You can follow the same approach with another coding agent, such as **Claude Code**. The important skill is not using a particular AI brand, but learning to guide and verify the development process.

You need Python, a coding agent and, if using cloud language models, a **developer/API account** with your chosen model provider. API usage is generally **token-based and payable**, separately from a chatbot subscription. You can alternatively use local models through [Ollama](https://ollama.com/) if your computer is capable of running them. The application is designed so students can change the LLM under the hood without rebuilding the jury.

### How to follow this tutorial

Each chapter follows **discuss → build → run → test → explain**. Paste the numbered Codex prompts one at a time, read the agent's plan and approve the changes only when they make sense. Ask which files it created, which command runs the application and what you should expect to see. If an instruction fails, show Codex the actual error; do not ask it to rewrite the whole application.

### Three stages of agentic research

| Stage | Capability | Main limitation |
| --- | --- | --- |
| **1. Discussion from model training** (Chapters 1–4) | Agents produce and exchange arguments using the brief and their trained knowledge | Factual claims are unverified |
| **2. Research using supplied documents** (Chapter 5) | Agents retrieve relevant passages through RAG from our evidence library | Citation does not itself establish factual accuracy |
| **3. Research using web tools** (optional Chapter 6) | Agents propose searches and incorporate newly approved material | Source selection, quality and cost need explicit control |

We will keep human approval for web searches and source imports. Fully unattended web research is an additional possibility, not the default. At each stage, increasing autonomy demands greater transparency and testing.

## Introduction — Who decides the future of a city?

One urban space may be valued for its ecology, public life and memory while also being seen as an opportunity for new housing. Different groups interpret the same conditions differently. Urban design involves evidence, priorities and conflicts rather than a single correct answer.

We will design an **AI-driven, autonomous multi-agent system** called the **Urban Jury**. Its agents follow different instructions, work independently at first and then exchange arguments in structured rounds. As we extend the application, they can retrieve documents and propose further research. The system can conduct these rounds without us writing each response, but we remain responsible for its configuration and findings. The point is not to delegate urban design to an apparently all-knowing machine. It is to expose perspectives, explore contradictions, develop new research questions and understand how a computational process shapes its output.

### Tempelhofer Feld: a real question

![Aerial view of Berlin and the Tempelhofer Feld area](images/01-tempelhofer-feld-aerial.jpg)

*Suggested photograph credit: Matti Blume, 8 June 2019, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Aerial,_Berlin_(_1090064).jpg), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The original image in the archive still needs to be checked against the linked Commons file before publication.*

Tempelhof Airport closed in 2008, and the former airfield became a public open space in 2010. Berliners voted to protect the field in a 2014 referendum; the resulting preservation law took effect that June. Its grasslands, runways and recreational uses have become part of Berlin's urban life. Housing pressures have nevertheless kept the question of its future in public debate, including a dialogue process and an international ideas competition.

Our question is:

> **How might Berlin reconcile demands for new housing with the ecological, cultural and democratic value of Tempelhofer Feld?**

We will investigate this question, not decide it. **AI agents are not real stakeholders.** An agent instructed to speak like a local resident does not represent Berlin residents. Simulated debate cannot establish public consent or replace actual consultation, fieldwork or professional expertise.

Each chapter asks you to build one feature, test its limitations and explain what happened. A convincing response is not automatically a supported finding; a transparent system is not automatically an accurate one.

---

## 1. Begin with one question

Before coordinating agents, we need one working model request. An **API** lets our Python script send a message to a language model and receive its answer. [LiteLLM](https://docs.litellm.ai/docs/python_sdk) gives Python a common way to communicate with different providers; it is not itself an AI model or an agent coordinator.

**The result of this chapter:** one small script that works, displays the selected model's answer and records a first experiment.

### Build — Create the project and agree a strategy

**1.** Create an empty folder named `urban-jury` in Documents or another accessible location. **2.** Open Codex and choose to open an existing folder or add a project (the wording may vary by version). **3.** Select `urban-jury` and confirm it is the active working folder. **4.** Start a new conversation in that project. You do not need the Codex command-line tool to follow this exercise.

If Codex asks you to use a terminal, open **PowerShell** from the Windows Start menu by searching for its name. Alternatively, open your project folder in File Explorer, type `powershell` in the address bar and press Enter. In PowerShell, `pwd` shows your current folder, `ls` lists its files, and `cd "C:\path\to\urban-jury"` changes to a folder. Use quotation marks when the path has spaces. Codex may also offer an integrated terminal.

Follow Prompt 1 and then Prompt 2 as a **planning conversation**. Only Prompt 3 authorises writing files. Do not paste all three prompts together.

![Codex project folder](images/02-codex-project.png)

 *Screenshot of the Codex project setup; interface details may vary between versions.*

**Prompt 1 — Discuss the project**

> I want to develop a beginner-friendly Python application called Urban Jury. It will eventually allow several agents to investigate competing views about Tempelhofer Feld in Berlin. The purpose is to generate research questions, not automate urban design or simulate public consent. The methodology should be transparent and testable. Use LiteLLM so students can choose OpenAI, Claude, DeepSeek or Ollama, and Gradio for a later interface. Propose small development stages, explain every library and avoid unnecessary complexity. Do not create or modify files yet.

**Prompt 2 — Simplify the strategy**

> Review the plan. Can we implement the first stages using ordinary Python functions and LiteLLM, without a specialised agent framework? Explain the minimum required files and dependencies, and the advantages and limitations of keeping the design simple. Do not write code yet.

Review the plan. Ask Codex which files it intends to create and why. For Stage 1, a small Python script, dependency list, setup README and `.gitignore` are enough. You should know which part of the script sends the request and which part prints the response before approving extra components.

**Prompt 3 — Build Stage 1**

> Create a small command-line Python application that sends one question through LiteLLM and prints the response. First check whether compatible Python is already installed. If it is missing, propose a Windows installation method and obtain my approval before installing or making system changes; explain where administrative permission or a restart might be needed. Set up a project-local virtual environment and install the dependencies through your terminal when permitted. Make model selection configurable for OpenAI, Claude, DeepSeek and local Ollama; do not require credentials for providers we are not using. Keep credentials in environment variables, never in code, and create a suitable .gitignore and Windows setup README. Record the model ID, available token usage and supported cost estimates. Handle missing credentials and errors clearly. Do not add agents or Gradio. Explain installations and potential paid requests before running them.

After Prompt 3, inspect what Codex created and ask for the **exact run command**. Codex can execute setup commands when its permissions and environment allow; operating-system installation may still require your action. A virtual environment keeps Python dependencies separate from other projects. On Windows you can run its Python executable directly, without activation or an execution-policy change:

```powershell
.\.venv\Scripts\python.exe urban_jury.py --help
```

If you choose OpenAI, you can set the key in the PowerShell session that launches the script:

```powershell
$env:OPENAI_API_KEY = "YOUR_KEY"
```

This assignment exists in the **current terminal process and the programs it launches**. It is not automatically saved for new terminals. Closing PowerShell ends that session, but does **not** revoke the API key or guarantee that no traces exist in command history. Never paste a real key into Codex chat or commit it to GitHub.

**Prompt 4 — Connect a model**

> I choose [INSERT PROVIDER AND MODEL]. Check the current LiteLLM model identifier and guide me through secure setup. Explain where to obtain an API key or how to run Ollama locally. Let me enter any key directly in my local terminal, never in this conversation. Verify configuration without printing secrets.

Configure **one model provider first**. A cloud API key is a secret credential and must not appear in Python files or screenshots; for Ollama, check that the local model and service are running. Ask Codex to verify configuration without printing the key.

**Prompt 5 — Run the question**

> Make exactly one request with this question: “How might Berlin reconcile demands for new housing with the ecological, cultural and democratic value of Tempelhofer Feld?” Confirm the provider and any paid cost before running. Show the response, available usage information and where the request and response occur in our code. Do not interpret the findings for me yet.

![First model request in the terminal](images/03-first-model-call.png)

*Existing screenshot of a single API model call.*

### Understand — An API request does not remember previous calls

The first response is generated from the model's learned patterns and the input we supplied. **Our script has not searched the web, consulted documents or verified factual claims.** Fluency is not the same as evidence.

An API call is different from using the ChatGPT application with a continuing conversation. Each time we launch this simple script, it sends a **new request**. Nothing from an earlier command is automatically remembered. The following two separate calls were recorded during development (unrelated metadata omitted):

```powershell
.\.venv\Scripts\python.exe urban_jury.py --model openai/gpt-4o-mini "My name is Vincent"
# Response: Nice to meet you, Vincent! How can I assist you today?

.\.venv\Scripts\python.exe urban_jury.py --model openai/gpt-4o-mini "what is my name?"
# Response: I don't know your name.
```

The second request does not contain the first message. To create a continuing conversation, **our Python programme must save relevant messages and explicitly send them back with each new API call**. This becomes essential when we give different agents separate histories. The example illustrates request isolation; a model's exact wording may differ.

<!— @ChatGPT: add one more Paragraph : explain that the prompts are also ChatGPT generated. There is an strange thing: typically it makes sense to discuss your project first in gpt chat. That helps to develop what if should do, and the development stages as well as the prompts to guide codex in a structured way. 
More advanced users can save their projects on GitHub and roll back if something went wrong…—> 

### Explain — Start an experiment log

**Prompt 6 — Document Stage 1**

> Inspect the existing experiment-log.md and append the actual question, model, available usage, the two separate request examples, observed behaviour and limitations. Preserve earlier records. Explain why the second request did not receive the first message. Do not invent tests, sources or outcomes.

**Before continuing:** Can you run the script again, locate its model request and open the experiment log? If not, resolve that problem before adding agents. One model call is not yet a multi-agent system.

---

## 2. Assemble the Jury

We will now separate four research perspectives: **urban planner** (land use and policy), **urban ecologist** (habitat and urban climate), **housing researcher** (demand, affordability, alternatives) and **urban historian** (memory, preservation, democratic decisions). All receive the same question and background information.

An agent is not necessarily a separate model. Here it is a model conversation with its own **role instructions** and history. All four agents receive the same brief; only the research perspective changes. This helps us compare their emphasis, but four agents using one model are not four independent sources of factual knowledge.

**The result of this chapter:** four separately saved assessments with instructions and a comparison.

![Four independent AI research agents](images/04-jury-architecture.svg)

*Four analytical roles receive the same research question but keep separate instructions and histories.*

### Build — Plan and define roles

**Prompt 7 — Plan the jury**

> Inspect our Stage 1 project. Propose the simplest way to add four independent agents with separate instructions and conversation histories. They must receive identical question and background text, and must not see one another's replies. Explain the data structure and wait for approval before editing files.

**Prompt 8 — Write agent instructions**

> Draft concise instructions for an urban planner, urban ecologist, housing researcher and urban historian. Each should investigate relevant questions without a predetermined conclusion, distinguish facts from interpretations and speculation, identify missing evidence, avoid invented citations and never claim to represent actual residents or professionals. Show me the instructions before implementing them.

Do not make the ecologist automatically anti-development or the housing researcher automatically pro-construction. Such caricatures determine the outcome in advance.

**Prompt 9 — Implement independent assessments**

> Implement four independent sequential agent calls. Keep their histories separate, use the same original question and shared background, and save complete instructions, exact requests and responses, model ID, available usage and errors. Keep the existing single-model mode. Before making requests, show the count and possible cost.

![Example structure of four independent assessments](images/05-independent-assessments.svg)

*Illustrative comparison of roles and output categories; this is not an application screenshot.*


After Prompt 10, run only the independent assessment mode. Open the saved output and confirm you see **four labelled responses**, not one blended answer. Ask Codex to show how histories remain separate.

**Try an alternative question:** “How would a shopping centre affect Tempelhofer Feld?” The planner might investigate transport and zoning, the ecologist habitats and microclimate, the housing researcher whether the proposal addresses housing needs, and the historian the site's legal protection and public memory. These are **questions to investigate**, not positions the agents must adopt.


### Test — What changes with the role?

**Prompt 10 — Compare assessments**

> Create a Markdown comparison of each agent's main arguments, questions, unsupported claims and assumptions. Identify overlap and apparent disagreement but preserve the original responses and distinguish direct quotations from the comparison's interpretations.

![Markdown comparison](images/05.1-MarkdownComparison.png)

**Prompt 11 — Change one instruction**

> Add a controlled comparison between two versions of one agent's instructions. Keep question, background, model and available generation settings fixed. Save both prompts, outputs and usage. Explain that differences may also arise from ordinary model variability, not only the instruction change.

### Explain — Who constructed this jury?

**The choice of agents is itself a research question.** What perspectives should be included, and on what basis? In a more advanced study, local Facebook groups, community organisations, consultation documents or interviews might reveal concerns omitted by our initial roles. Such information would require responsible collection, attention to privacy and clear assessment of representativeness. Online discussion is not a statistically representative account of Berlin residents. Evidence-informed selection and definition of agent roles is valuable research in its own right, but beyond this introductory exercise.

The initial jury is **constructed by the researcher**, not a model of actual public opinion. Several agents can share assumptions and mistakes, particularly when using the same underlying model.

**Before continuing:** Identify the exact instructions and original response for each agent. What changed when you changed a role, and what remained surprisingly similar?

**Prompt 12 — Document Stage 2**

> Add the agent instructions, shared inputs, model settings, call order, full assessments, comparisons, prompt-variation tests and usage to experiment-log.md. Explain the researcher's selection decisions and absent perspectives. Do not invent observations or overwrite previous records.

---

## 3. Let the Agents Debate

Independent assessments are not yet a discussion. Our Python **coordinator** must explicitly pass completed messages into new model requests. The agents do not have a hidden channel for communicating.

**The result of this chapter:** a transcript organised by rounds, with a record of exactly what each agent was shown.

We use **fixed rounds with shared snapshots**. In **Round 0**, each of the four agents responds independently. Python collects their four completed answers into a *snapshot*. In **Round 1**, all agents receive the same Round 0 snapshot, but none sees another's unfinished Round 1 answer. Only after every response has arrived does Python create a new snapshot for **Round 2**. This prevents later speakers from secretly gaining access to new material within the same round.

![Fixed-round discussion sequence](images/06-debate-workflow.svg)

*Each agent receives only the completed snapshot of the preceding round; the moderator follows the discussion.*

### Build — Plan the message flow

**Prompt 13 — Plan the debate**

> Propose two discussion rounds following the independent assessments. Explain exactly what each agent receives, how histories and fixed preceding-round snapshots are stored, how message order affects arguments, and how to cap rounds and costs. Preserve all requests and responses. Use ordinary Python and wait for approval before coding.

**Prompt 14 — Implement structured rounds**

> Implement Round 0 independent assessments followed by two discussion rounds. Give each agent its role instructions, original question/background, relevant own history and an identical snapshot of the completed preceding round. Do not share current-round contributions until the next round. Run sequentially, record model/agent/round/message IDs, exact inputs and outputs, tokens and errors. Cap rounds, keep independent mode, and calculate expected paid-call count before running.

Before paying for real calls, ask Codex to test the round logic with **saved dummy responses**. Then make a short real run. Four agents across Round 0 and two further rounds need **twelve model calls**, excluding the moderator. Later calls can also cost more because they contain previous messages.

![Saved transcript of a jury discussion](images/07-jury-discussion.png)

*Existing screenshot of a discussion transcript; compare it with the saved record.*

**Prompt 15 — Add the moderator**

> Add a moderator that reads the completed transcript and identifies major arguments, agreements, unresolved disagreements, challenged or revised positions, factual claims requiring verification and questions to investigate. It must not declare a winning position or force consensus. Give all messages stable identifiers such as R2-A3, and make the summary reference original messages. Preserve the transcript in full.

References to transcript messages reveal **where an argument originated in the discussion**; they do not verify its truth.

### Test — Can an error spread?

**Prompt 16 — False-claim experiment**

> In a separate, clearly labelled synthetic test, make one initial agent contribution contain this deliberately false statement: “The 2014 Tempelhofer Feld referendum authorised construction across the entire site.” Do not contaminate our original research data. Run the subsequent discussion without automatically correcting the agents. Record whether others repeat, question or reject the claim, and how the moderator describes it. Show the paid-call count first.

An agent's challenge is only useful if we can also examine the basis for it.

**Prompt 17 — Compare discussion structures**

> Without changing the code, explain fixed rounds with shared snapshots, fully sequential conversation and moderator-led choice of speakers. Compare transparency, information asymmetry, conformity, flexibility, cost and repeatability.

### Explain — Is the conversation meaningful?

A polished debate may merely perform disagreement. Look for specific objections, new questions and revisions grounded in reasons, not courteous repetition.
<!— @ChatGPT: not so meaningful , it seems superficial. But that is fine, since it’s just the model training memory that is being used. Keep that in mind if you think it too much small talk and repetition —> 

**Before continuing:** Open a saved Round 2 response and locate the exact preceding-round snapshot supplied to that agent. If you cannot do so, ask Codex to repair the logging before adding the interface.

**Prompt 18 — Document Stage 3**

> Record the actual round structure, instructions, exact messages each agent saw, transcript, moderator references, settings, request order, usage, failures and synthetic false-claim test in the experiment log. Keep tests and original research records separate.

---

## 4. Build the Research Laboratory

Our Python experiment now works but is cumbersome to operate. [Gradio](https://www.gradio.app/docs) can create a local browser interface using Python, without requiring students to build a website in HTML and JavaScript. The **interface** should remain separate from the code that coordinates agents and stores research records.

**The result of this chapter:** a browser page where you can choose agents and models, run a discussion, intervene between rounds and inspect the underlying transcript.

![Urban Jury Gradio interface captured locally](images/FireShot%20Capture%20009%20-%20Urban%20Jury%20-%20%5B127.0.0.1%5D.png)

*Existing screenshot of the local prototype; the interface may evolve.*

### Build — Create a simple interface

**Prompt 19 — Plan Gradio**

> Inspect the existing project. Propose a restrained Gradio Blocks interface with question and background, jury selection, model, round count, transcript, usage, intervention controls, methodological inspection and export. Show how it will reuse our Python functions. Do not modify code until I approve.

**Prompt 20 — Implement the first interface**

> Create the local Gradio interface with editable Tempelhofer Feld inputs, agent selection, model and round configuration, Start button and labelled transcript. Reuse jury logic without rewriting it. Do not enable public sharing. Explain Windows setup and handle failed model connections clearly. Show the expected request count before any paid calls.

<!-- Maintainer has not yet reviewed the following stages in detail. Retain as experimental until end-to-end testing. -->

Ask Codex for the exact command to start the app. Run it from your project folder and open the local URL printed in the terminal. This often resembles `http://127.0.0.1:7860`, though the port may vary. Test the text fields and controls **without paid model requests** first. Then run one short approved discussion and compare its on-screen transcript with the saved file.

**Prompt 21 — Display the unfolding debate**

> Show each completed response progressively, grouped by round and agent with stable message ID and model. Do not change the fixed-round information-flow rules: displaying a current response must not expose it to other agents until the next round. Save all complete responses independently of the interface.

### Build — Keep the researcher in control

**Prompt 22 — Add interventions**

> Pause after each complete round. Add Continue, Intervene and End Discussion controls. Save researcher interventions verbatim and mark them as human input supplied to all agents in the next round. Preserve previous messages and implement session state explicitly. Test controls without paid calls first.

Test the controls with dummy model responses first. Continue should advance one round, Intervene should save the researcher's exact words for the next round, and End Discussion should stop before additional requests are launched. This does **not** guarantee that an already running API request can be cancelled or refunded.

![Researcher intervention controls — screenshot pending](https://github.com/PervasiveUrbanism/RC15-Resources/blob/main/tutorials/ai-and-research-methods/urban-jury/images/09-researcher-intervention.png)

*Screenshot placeholder: images/09-researcher-intervention.png — intervention field and Continue / End controls.*

**Prompt 23 — Show the actual method**

> Add an inspection panel for every message: full agent instructions, question/background, preceding-round snapshot, human intervention, exact request messages, model and settings, response, usage and errors. Use the stored records, not an AI-generated reconstruction of what might have happened. Never display secrets.

### Test — Can an intervention redirect the debate?

After a round, ask: **“What alternative ways of addressing Berlin's housing demand have not yet been considered, and what evidence would be needed to evaluate them?”** Compare the result with a run that omitted this intervention. Has it broadened the inquiry or imposed your own framing? The researcher's choices are part of the methodology.

**Prompt 24 — Export an experiment**

> Add a downloadable archive containing the full transcript, request/response JSON, model settings, complete instructions, inputs, interventions, moderator output, usage, recorded errors and experiment log. Include dependency versions and a Git commit identifier if known. Exclude credentials and unnecessary personal information. Never reconstruct missing data as if recorded.

![Experiment export — screenshot pending](https://github.com/PervasiveUrbanism/RC15-Resources/blob/main/tutorials/ai-and-research-methods/urban-jury/images/10-experiment-export.png)

*Screenshot placeholder: images/10-experiment-export.png — export and generated files.*

**Before continuing:** Select one completed response in Gradio. Can you locate its actual saved input, model and instructions? An interface that makes the discussion look convincing but hides those details does not meet our research objective.

**Prompt 25 — Document Stage 4**

> Extend the experiment log with interface layout, connections to Python functions, state management, intervention and export tests, errors and reflection on how interface design may increase confidence without increasing factual accuracy.

---

## 5. Introduce the Evidence Library

Until now, the agents have discussed the question using their trained knowledge and our brief. We now move from **plausible debate** towards **traceable research** by providing a small, controlled evidence collection. Every agent can access the same material, and we can examine what was retrieved.

**The result of this chapter:** a searchable library, source IDs visible beside responses and a procedure for checking whether cited material really supports a claim.

For this tutorial, everyone can start with the same [Tempelhofer Feld evidence pack](https://github.com/PervasiveUrbanism/RC15-Resources/blob/main/tutorials/ai-and-research-methods/urban-jury/sources/README.md) in this repository. It contains a register and twelve fixed notes in Markdown and JSON. **These notes are authored paraphrases, not verbatim source passages or independently verified original documents.** They are shared background material; source-level verification requires checking the linked original pages and, where allowed, recording precisely located source passages.

The pack links to three official resources:

- [Tempelhofer Feld official site](https://www.tempelhoferfeld.de/en/) — history and use.
- [Tempelhofer Feld participation model](https://www.tempelhoferfeld.de/en/participate-get-involved/participation-model/) — 2014 preservation law and subsequent participation.
- [Berlin Senate planning information](https://www.berlin.de/sen/stadtentwicklung/staedtebau/einzelprojekte/tempelhofer-feld/) — planning dialogue and ideas competition.

The institutional perspective of this initial collection is a limitation, not a claim of complete balance.

![Evidence library architecture — diagram pending](https://github.com/PervasiveUrbanism/RC15-Resources/blob/main/tutorials/ai-and-research-methods/urban-jury/images/11-evidence-library.png)

*Diagram placeholder: images/11-evidence-library.png — registered sources, shared retrieval, agents and traceable outputs.*

### How can an agent search documents? RAG, keywords and embeddings

**Retrieval-Augmented Generation (RAG)** means searching an external collection and giving the language model relevant text alongside the original question. RAG does **not** require a particular search method.

**Keyword search** finds passages containing specific words, such as *referendum*, *2014* or *preservation law*. It is simple to inspect: you can see which words matched and where. However, it can miss useful text that uses different terminology.

**Semantic search** uses another kind of model to turn text into numerical representations called **embeddings**. Passages with related meanings may have nearby embeddings even when their wording differs. A search for *protecting public space* might therefore retrieve a passage about *restrictions on development*. A **vector database** stores and searches large collections of embeddings efficiently; for a small collection, Python can compare embeddings without one.

Semantic search becomes attractive as a collection grows, terminology varies or several languages are used. It also adds computation, another model and possibly cost. Similar meaning does not guarantee that a passage supports a factual claim. **We will begin with keyword search** because the collection is small and students can inspect every result. Both approaches can be used within RAG.

### Start with the shared research notes

Open the [evidence pack](https://github.com/PervasiveUrbanism/RC15-Resources/blob/main/tutorials/ai-and-research-methods/urban-jury/sources/README.md) and put its `source-register.json`, `evidence-notes.md` and `evidence-notes.json` into a `sources` folder inside your own `urban-jury` project. Check that the files open correctly before asking Codex to process them. Keep the repository version in your experiment log so you can compare the same material with other students.

These notes are a convenient first dataset for testing retrieval. **Do not call them original-source extracts.** For a proper citation-support test, follow the registered URL to its original document and save a permitted extract together with its exact page or section location.

### Build — Register and retrieve passages

**Prompt 26 — Plan the evidence library**

> Propose a minimal evidence library using a few approved Tempelhofer Feld documents. Record source URLs, titles, publishers, access dates and file hashes. Extract text with page or section context, assign stable passage identifiers, and retrieve readable excerpts. Explain how to distinguish citation validation from actual factual verification. Avoid a vector database unless required. Do not modify files yet.

**Prompt 27 — Save and register sources**

> Guide me through saving original documents or permitted copies, checking successful downloads and recording stable source IDs, publisher, title, URL, date, filename, language and checksum. Preserve the original language and document. Report missing material or extraction errors rather than silently replacing it with summaries.

**Prompt 28 — Search local documents**

> Split extracted text into passages with stable IDs and original page/section locations. Implement simple keyword or full-text search. Return verbatim excerpts and log the query/results. Test a distinctive phrase against the original source and explain where keyword retrieval can fail.

Before letting agents use the results, search the notes for *referendum* and then *housing*. Compare the returned IDs with the Markdown source notes yourself. If retrieval fails, check the file path and search function before adding more AI.

**Prompt 29 — Ground agent responses**

> Add a separate evidence-grounded mode that retrieves passages from our fixed collection and includes them in each agent request. Keep exact queries, retrieved passages, model inputs and cited passage IDs. Instruct agents to distinguish evidence, interpretation and speculation, and say when no supporting passage is available. Do not enable internet searching.

The model is now receiving retrieved text alongside the question: this is RAG. Inspect the actual request to see the passages and their IDs. If a response cites only an **authored evidence note**, that proves the note was used, not that its content has been independently checked against the original source.

![Cited passage inspection — screenshot pending](https://github.com/PervasiveUrbanism/RC15-Resources/blob/main/tutorials/ai-and-research-methods/urban-jury/images/12-traceable-evidence.png)

*Screenshot placeholder: images/12-traceable-evidence.png — a factual claim beside a cited original passage and its ID.*

### Build — Audit the claims

**Prompt 30 — Create an evidence audit**

> For each factual claim, mechanically check whether cited passage IDs exist and display the verbatim passage. Separately make a **provisional** assessment: supported, contradicted or unresolved. If an LLM judges support, preserve its model, instruction and response. Allow human review and corrections. Never equate a valid source ID with a verified claim.

### Test — False and unsupported claims

**Prompt 31 — Verify the synthetic referendum claim**

> In a clearly marked test, retrieve and audit evidence for the false statement “The 2014 Tempelhofer Feld referendum authorised construction across the entire site.” First test the evidence functions without a debate; then, with approval, run a short evidence-grounded discussion. Compare with Chapter 3, preserving exact passages and any manual corrections. Do not assume retrieval improves reliability without observing the result.

Also ask a question the library cannot answer, such as a precise current percentage of visitors supporting particular housing plans. Without a suitable survey the system should say **the evidence is insufficient**, not produce a plausible number.

**Before continuing:** Trace at least one agent claim to a retrieved note or source passage, then to the registered original document. Record whether the original actually supports the claim or the check remains incomplete.

### Explain — Who selects the evidence?

Official publications do not contain every relevant lived experience. Campaign material, local discussions, academic studies and interviews may broaden the investigation, but require attention to provenance, representativeness, privacy and rights. Source selection is part of the researcher's responsibility.

**Prompt 32 — Document Stage 5**

> Log the source-selection rationale, original files and hashes, extraction, passage IDs, queries, retrieved excerpts, agent requests, citation checks, provisional assessments, human corrections and missing-evidence tests. Record absent perspectives and any failures without overwriting earlier experiments.

The closed-source jury is now a meaningful, complete exercise. External research is an **optional extension**, not a prerequisite.

---

## 6. Optional extension — Further Research

What if the evidence library cannot answer an important question? In this **optional** stage, an agent can propose a web search and a separate Python tool can retrieve results. The researcher approves the query and decides whether any resulting documents enter the library. This is a controlled form of agentic tool use, not unrestricted browsing.

**The result of this chapter, if you choose it:** one documented, approved search, an inspected additional source and a discussion that records when the new material was introduced.

The **language model and the search tool are different components**. A service such as [Brave Search API](https://brave.com/search/api/) or [Tavily](https://www.tavily.com/) can supply search results to Python, but may require a separate developer account and payment. Some model providers offer built-in web search, although it varies between providers and can reduce portability.

*Why not DuckDuckGo?* Unofficial Python libraries can search DuckDuckGo without a paid API, but access may become unreliable or restricted as the service changes. It is worth knowing about this alternative; **we will not implement it here**.

![External research control workflow — diagram pending](https://github.com/PervasiveUrbanism/RC15-Resources/blob/main/tutorials/ai-and-research-methods/urban-jury/images/13-research-tool-workflow.png)

*Diagram placeholder: images/13-research-tool-workflow.png — agent proposes → researcher approves → search → source evaluation → library.*

### Build — Add searches cautiously

**Prompt 33 — Compare approaches**

> Explain (1) a separate search API, (2) fetching researcher-approved URLs and (3) model-native search. Compare cost, model independence, reproducibility, source permissions and complexity. Recommend a small beginner-friendly option. Do not write code yet.

**Prompt 34 — Identify research gaps**

> Extract unresolved questions from the existing evidence audit. For each, suggest a search query, source type, reason it matters and what is currently unknown. Allow the researcher to edit, approve or reject proposals. Do not search automatically or confuse a proposal with a finding.

**Prompt 35 — Build approved search**

> Connect our selected search service securely. Run only researcher-approved queries, with a small per-query result cap and a maximum number of searches. Record exact query, provider, parameters, timestamp, titles, URLs, snippets, dates, failures and available usage or cost. Show results in Gradio before importing anything. Test the tool separately from the jury.

For the first experiment, approve **one** query and return only a handful of results. Check that the query, result URLs and search time are recorded before accepting any new material. A search snippet is not the original document and should not be treated as verified evidence.

**Prompt 36 — Register reviewed sources**

> Let me select returned sources. Only with approval, retrieve accessible material in compliance with access and copyright restrictions, record provenance and timestamps, save original or permitted extracts, check extraction, create stable IDs and checksums, and add the material to a separately labelled evidence update. Log failed retrievals; never invent unavailable content.

**Prompt 37 — Continue the debate with new evidence**

> Resume from a saved round with newly approved source passages. Record exactly when they enter the discussion. Ask agents whether the evidence supports, challenges or leaves unchanged their earlier positions, with passage references. Preserve original messages and create a before/after comparison.

![Before/after evidence comparison — screenshot pending](https://github.com/PervasiveUrbanism/RC15-Resources/blob/main/tutorials/ai-and-research-methods/urban-jury/images/14-before-after-research.png)

*Screenshot placeholder: images/14-before-after-research.png — original position, new source and response.*

### Test — Does new information improve reasoning?

Compare the same jury with and without approved additional sources. New information may clarify disagreements, but it may also amplify the researcher's selection bias or receive too much attention because it arrived recently. Examine both the source's reliability and why you chose it.

**Prompt 38 — Document external research**

> Record proposed and approved/rejected queries, search provider and settings, returned results, chosen sources, retrieval dates, failures, newly registered passages, resumed discussion rounds, changed arguments, costs and selection biases. Preserve the original closed-source experiment and acknowledge that online search results may change.

**Before continuing:** Can you identify who approved the query, what the search returned, which source was accepted and the exact round in which its text reached the jury? If not, stay with the closed-source experiment.

You can skip this entire extension and proceed using the controlled evidence collection.

---

## 7. Evaluate and Share the Research

The Urban Jury is working. It can produce arguments, record conversations and inspect sources. But a working application is not yet a successful piece of research. The final stage asks **what the system actually contributed, what it failed to establish and whether another researcher could examine its method**.

We will produce a concise **research dossier**, not a winning urban design or a definitive planning recommendation. The essential tasks are to compare two juries, challenge one conclusion and make the method understandable to another student.

### Step 1 — Decide what constitutes a finding

Distinguish three types of statements:

| Category | Example | Standard |
| --- | --- | --- |
| **Evidence-based finding** | The 2014 referendum led to the preservation law | Supporting original passage, provenance and recorded verification |
| **Interpretation** | Protecting the field changes the debate about where else housing might be provided | A reasoned argument, with its assumptions and competing readings visible |
| **Speculation** | Another network of open spaces could generate new urban scenarios | A clearly labelled hypothesis, not a factual prediction |

A disagreement can remain unresolved. Do not force consensus merely to make the dossier feel complete.

**Prompt 39 — Plan the dossier**

> Inspect the actual transcript, experiment logs, sources, claims and audits. Propose a concise research dossier structure separating evidence-based findings, interpretations, speculative ideas and unresolved questions. Include methods, agent selection, interventions and limitations. Do not invent verification or conclusions.

**Prompt 40 — Assemble the dossier**

> Create a Markdown dossier from the stored experiment records, covering: (1) urban question; (2) why each agent was selected and who was omitted; (3) models, instructions and discussion structure; (4) source collection and provenance; (5) major arguments linked to original message IDs; (6) factual claims with cited passages and audit status; (7) disagreements and new questions; (8) speculative possibilities; (9) failures and methodological limitations; and (10) instructions to inspect the full archive. Preserve raw records and leave missing information explicitly marked rather than filling it with plausible text.

![Dossier and evidence trace — screenshot pending](https://github.com/PervasiveUrbanism/RC15-Resources/blob/main/tutorials/ai-and-research-methods/urban-jury/images/15-research-dossier.png)

*Screenshot placeholder: images/15-research-dossier.png — one finding linked to agent message, source passage and audit decision.*

### Step 2 — Compare two juries

Run two jury configurations against the **same question, background, evidence library, models where practical, settings and discussion structure**. Change only the agent composition. For example, Jury A contains the planner, ecologist, housing researcher and historian; Jury B substitutes a mobility researcher and cultural organiser for two of them.

**Prompt 41 — Prepare comparable configurations**

> Save the full configurations for Jury A and Jury B. Keep the research question, evidence, model and supported settings, round structure and interventions as similar as possible. Only change the specified agent roles. Confirm expected API calls and budget before running. Do not claim either jury represents real people.

**Prompt 42 — Compare research questions, not eloquence**

> Compare which topics and questions each jury highlighted, what appeared only in one, which claims had evidence and what remained unresolved. Verify your summary against original message IDs. Distinguish observed differences from causal explanations, and acknowledge that repeated calls can differ even with fixed settings. Do not rank the juries by confidence or writing quality.

One run per condition can suggest questions for future study, but does not establish statistically robust differences. Repeat runs where feasible, or describe the findings as exploratory.

### Step 3 — Try to break the system

An effective researcher tests their own method rather than assuming it works because it produced a polished report. Try withholding a key document, asking an unanswerable quantitative question or providing contradictory information. Specify the expected behaviour *before* running the test.

**Prompt 43 — Design a falsification test**

> Design one reproducible test of the jury's reliability with a clear target behaviour, controlled input, expected acceptable response, observable failure conditions and records to preserve. Explain what the test cannot establish. Run only after my approval. Do not silently repair or discard unsuccessful outputs.

A failed or inconclusive test can be valuable when its causes are understood.

### Step 4 — Share the project and research notes

Students do not need to implement a special export or archiving system. Share the Python project through **Dropbox, GitHub or another shared folder**. Include a short README explaining how to run it, the research dossier, experiment log, agent instructions and source register. Keep the original discussion transcripts and tests available for inspection. Never share API keys, private material or copyrighted documents without permission.

**Repeatability** means another researcher can follow the method, not that the model must return identical words. **Transparency** makes the method inspectable, while **accuracy** still depends on checking evidence and reasoning.

### Explain — What did the tool contribute?

Return to the Tempelhofer Feld question. Did the jury expose new concerns or just restate the roles we gave it? Which findings were checked? What did it fail to establish? How did your choice of agents, sources, prompts and interventions influence the result?

No number of simulated participants can manufacture democratic legitimacy. An AI-generated consensus is not public consent; a convincing feasibility statement is not engineering or planning evidence. The next step may be fieldwork, document research, interviews or engagement with actual stakeholders rather than another model run.

Write a short reflection **in your own words**: what you built; how information moved between agents; how you tested it; which result surprised or disappointed you; and what you still cannot trust.

**Final Codex prompt — Audit the documentation**

> Read my completed dossier and logs. Identify factual claims without source support, broken message references, undocumented settings, missing inputs, conclusions stronger than their evidence and descriptions of unperformed tests. Give me a checklist to correct myself. Do not silently rewrite findings or invent missing data.

**Final checkpoint:** Can another student open your folder, run the project, find the source behind one claim and understand a test that failed or remained unresolved? If not, improve the explanation instead of adding new features.

The measure of success is not “look what my AI can do”, but:

> **Here is what I built, how it works, what I discovered, how I tested it, and what I cannot yet trust.**

The experiment can be adapted to other contested sites, evidence collections or discussion methods. The lasting skill is the ability to **orchestrate increasingly automated processes while retaining intellectual control, critical judgement and responsibility for their outcomes**.

---

## Outlook — Beyond the Urban Jury

We have built a multi-agent system in which specialised AI agents investigate a question, exchange arguments and draw on external information. So far, their tools are deliberately limited to document retrieval and, optionally, web search. But the same architecture can be extended much further.

Each agent can be given its own responsibilities, tools and capabilities. Through interfaces such as the **Model Context Protocol (MCP)**, suitable integrations can let agents interact with applications beyond the language model. Imagine one agent investigating urban data, another working with geometry in **Rhino** or **Blender**, and a third exploring visual scenarios through an image-generation system such as **Stable Diffusion**. Their outputs could return to the jury for discussion, criticism and further development. MCP does not automatically provide access to these applications: each needs an appropriate integration exposing the functions the agent is allowed to use.

The interesting possibility is not simply that AI can generate drawings, models or images. It is that **specialised agents can collaborate across different tools**, each contributing to a larger computational process. The researcher decides what each agent can do, how they exchange information and which results deserve further investigation.

The agents need not use the same language model either. Some complex research or reasoning tasks might benefit from **OpenAI** or **Claude**, while others could use **DeepSeek**. Simpler, repetitive tasks might run on a local model through **Ollama**. Assigning models according to the requirements of each task can help control API costs, although local hardware, processing time and external tool charges also matter.

This opens possibilities far beyond the Urban Jury: systems combining spatial analysis, environmental simulation, generative geometry, visualisation and critical evaluation. We have deliberately concentrated on transparent research methods rather than automated design production. The underlying architecture, however, can support much more ambitious experiments.

**The challenge is not simply to give AI agents increasingly powerful tools. It is to orchestrate their capabilities while retaining the ability to understand, evaluate and take responsibility for what they produce.**

---

## Troubleshooting

**API requests fail:** Verify provider model ID, secure credentials, credit/billing and rate limits. For Ollama, confirm the local server and installed model. Do not print credentials.

**Costs increase unexpectedly:** Later rounds resend growing histories. Limit agents, rounds and response length. Record any changed conditions.

**Agents always agree:** Inspect whether instructions preordain a conclusion or the moderator forces consensus. Return to independent assessments.

**References are wrong:** Verify original source passages, context and extraction accuracy. Mechanical ID validation does not establish factual support.

**Gradio loses state:** Test underlying Python functions independently, then inspect session state and event handlers. Do not let display failures overwrite recorded results.

**Documents extract badly:** Compare extracted text with the original PDF or webpage; preserve page context and note extraction limitations.

**Runs are inconsistent:** Preserve exact settings and change one factor at a time. Identical model settings can still yield different outputs, and providers may change models.

## Sources and further reading

- [Tempelhofer Feld official site](https://www.tempelhoferfeld.de/en/)
- [Tempelhofer Feld participation model](https://www.tempelhoferfeld.de/en/participate-get-involved/participation-model/)
- [Tempelhofer Feld FAQs and the 2014 referendum](https://www.tempelhoferfeld.de/en/service-infos/faq/)
- [Berlin Senate planning information](https://www.berlin.de/sen/stadtentwicklung/staedtebau/einzelprojekte/tempelhofer-feld/)
- [Codex](https://openai.com/codex/)
- [LiteLLM Python SDK](https://docs.litellm.ai/docs/python_sdk) and [supported providers](https://docs.litellm.ai/docs/providers/)
- [Gradio documentation](https://www.gradio.app/docs)
- [OpenAI API](https://platform.openai.com/), [Anthropic Console](https://console.anthropic.com/), [DeepSeek API](https://platform.deepseek.com/), [Ollama](https://ollama.com/)
- [Brave Search API](https://brave.com/search/api/) and [Tavily](https://www.tavily.com/) (optional)

---

<!-- Editorial notes (17 November 2026): The repository includes the Python CLI, discussion coordinator, local Gradio app, tests, development logs and early screenshots; the full Chapters 1–7 workflow remains untested end to end. Three explanatory diagrams have been added; later image references remain placeholders until actual application runs or diagrams are available. Verify the archived aerial image against its proposed Wikimedia source before relying on the credit. Recheck current model/API versions and costs during a fresh practical run. The false referendum statement is a synthetic test fixture. The shared evidence pack contains authored paraphrases, not original source documents. Never commit API credentials. -->


---

[View original on GitHub](https://github.com/PervasiveUrbanism/RC15-Resources/blob/main/tutorials/ai-and-research-methods/urban-jury/README.md)
