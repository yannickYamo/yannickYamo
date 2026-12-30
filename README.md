# Yannick Maurice

**I’m an engineer and product leader interested in how AI learns, reasons and acts in the world.**

I’ve worked on motor control, LiDAR perception, EV charging, machine learning, virtual power plants and satellite networks. I’m now exploring how to build and evaluate AI systems.

[All projects](#portfolio) · [AI engineering course](#learn-how-to-build-ai-systems-you-can-trust-enough-to-ship) · [Engineering guides and templates](ai-product-engineering/README.md) · [Writing on product and growth](https://yannickmaurice.substack.com/)

## Featured projects

<table>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/yannickYamo/depot-twin"><strong>Depot Twin</strong></a> · Fleet operations and ML forecasting<br>
<a href="https://github.com/yannickYamo/depot-twin"><img width="100%" src="gallery/depot.png" alt="Robotaxi depot simulation"></a>
<p><strong>Can a fleet grow without a grid upgrade?</strong></p>
<p>Changing dispatch let the simulated depot serve <strong>650 robotaxis instead of 550</strong>. At 500, a fixed charging schedule cost less than the ML forecast-based plan.</p>
<a href="ai-product-engineering/physical-ai/depot-capacity/README.md">Compare dispatch rules</a> · <a href="https://github.com/yannickYamo/yannickYamo/tree/main/ai-product-engineering/case-studies/depot-twin">Try the forecasting lab</a>
</td>
<td width="50%" valign="top">
<a href="https://github.com/yannickYamo/Aftermath"><strong>Aftermath</strong></a> · Robotics and policy evaluation<br>
<a href="https://github.com/yannickYamo/Aftermath"><img width="100%" src="gallery/robot.png" alt="Simulated robot on a factory route"></a>
<p><strong>Can the robot still complete its usual routes after an update?</strong></p>
<p>Across 80 simulated walks, the update helped the robot complete 13 walks it had failed before. I held the release because it also <strong>failed seven walks it used to complete</strong>.</p>
<a href="ai-product-engineering/evaluations/paired-regression-testing/README.md">Test a policy update</a>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/yannickYamo/starthread"><strong>StarThread</strong></a> · Satellite network planning<br>
<a href="https://github.com/yannickYamo/starthread"><img width="100%" src="gallery/space.png" alt="Satellite coverage over Paris"></a>
<p><strong>How much bandwidth can a network promise?</strong></p>
<p>In my France simulation, the network met <strong>44.7% of demand in isolation</strong> and <strong>5.8%</strong> when regions competed for bandwidth.</p>
<a href="ai-product-engineering/physical-ai/shared-capacity/README.md">Replay the capacity test</a>
</td>
<td width="50%" valign="top">
<a href="https://github.com/yannickYamo/faultdeck"><strong>Faultdeck</strong></a> · AI agent reliability<br>
<a href="https://github.com/yannickYamo/faultdeck"><img width="100%" src="gallery/agent.png" alt="Faultdeck tool call investigation"></a>
<p><strong>Did a retry reserve the same room twice?</strong></p>
<p>In 152 local fault tests, the agent reported success on <strong>all 27 duplicate bookings</strong>. Faultdeck checked the database and caught every duplicate without a false alarm.</p>
<a href="ai-product-engineering/agents/retry-reconciliation/README.md">Check a retry</a>
</td>
</tr>
</table>

## Portfolio

[AI engineering course](#learn-how-to-build-ai-systems-you-can-trust-enough-to-ship) · [AI and developer tools](#ai-and-developer-tools) · [Robotics, space and infrastructure](#robotics-space-and-infrastructure) · [Product and growth](#product-and-growth) · [Experiments and education](#experiments-and-education)

### Learn how to build AI systems you can trust enough to ship.

🧪 **[AI Product Engineering](https://github.com/yannickYamo/yannickYamo/tree/main/ai-product-engineering)**

Pick a lab. Build a model or a checker, try to break it, then decide what you’d ship. Each lab has six experiments you can run offline.

🧾 **[Lab 01 · Can you fool a fact checker with a real quote?](https://github.com/yannickYamo/yannickYamo/tree/main/ai-product-engineering/case-studies/receipts)** - [AI agents, grounding, hallucination detection, evals, Python]

Swap the buyer and seller in an acquisition. The quote is real, the claim is false, and my checker lets it through. Try a fix against 339 saved cases and decide which claims need human review.

[![Receipts accepts a claim that reverses who bought whom.](ai-product-engineering/case-studies/receipts/swap.svg)](https://github.com/yannickYamo/yannickYamo/tree/main/ai-product-engineering/case-studies/receipts)

[Start Lab 01](https://github.com/yannickYamo/yannickYamo/tree/main/ai-product-engineering/case-studies/receipts) · [Explore the original Receipts project](https://github.com/yannickYamo/receipts)

🚐 **[Lab 02 · Would a better forecast get more riders home?](https://github.com/yannickYamo/yannickYamo/tree/main/ai-product-engineering/case-studies/depot-twin)** - [machine learning, forecasting, fleet operations, simulation, Python]

I let a robotaxi fleet planner see tomorrow’s ride requests. In one simulation, the share of rides served stayed at 87.72%. Run a 100-car depot, change the charging power and see when a better forecast finally helps.

[![Compare three forecasts over 26 weeks of Chicago ride demand.](ai-product-engineering/case-studies/depot-twin/forecast.svg)](https://github.com/yannickYamo/yannickYamo/tree/main/ai-product-engineering/case-studies/depot-twin)

[Start Lab 02](https://github.com/yannickYamo/yannickYamo/tree/main/ai-product-engineering/case-studies/depot-twin) · [Download the interactive lab](https://github.com/yannickYamo/yannickYamo/raw/refs/heads/main/ai-product-engineering/case-studies/depot-twin/lab.html) · [Explore the original Depot Twin project](https://github.com/yannickYamo/depot-twin)

[Download both labs and the engineering guides (ZIP)](https://github.com/yannickYamo/yannickYamo/archive/refs/heads/main.zip)

### AI and developer tools

🔁 **[Faultdeck](https://github.com/yannickYamo/faultdeck)** - [AI agents, reliability, evals, fault injection] - checks whether an AI agent repeated an action it had already completed, such as charging a customer twice after a timeout. It compares what the agent did with what the payment or booking system recorded, and blocks a release that causes duplicates.

✍️ **[Atelier](https://github.com/yannickYamo/atelier)** - [agentic systems, LLM evaluation, developer tools, CLI] - learns what good writing means to you from the pieces you admire, then writes new ones that way, at scale. Before it starts, it makes sure it has your context, so it gets both the substance and the form right. Blog posts, product requirement docs, contracts, release notes: anything a team writes often and wants to sound like itself.

🧾 **[receipts](https://github.com/yannickYamo/receipts)** - [AI safety, fact verification, evals, Python] - is a guard for AI agents that research the web: every claim carries a quote from a page that code fetched, or it gets cut. You can repeat what an agent tells you without redoing the research, and every cut is listed with its reason.

🐶 **[Pomeranian](https://github.com/yannickYamo/pomeranian)** - [product design, UX, design agent, software factories, coding agents] - helps coding agents design and test interfaces around the tasks people need to complete. In one experiment, users could see the next available time and book equipment in one click instead of filling out a three-step form. [Watch the 20-second demo](https://github.com/yannickYamo/pomeranian/blob/main/assets/before-after.mp4).

### Robotics, space and infrastructure

🦆 **[Aftermath](https://github.com/yannickYamo/Aftermath)** - [robotics, reinforcement learning, simulation, fleet deployment] - lets you disturb a walking robot in simulation, replay the fall and inspect how the controller responded. You can then train a new controller and compare both versions on the same routes.

🛰️ **[StarThread](https://github.com/yannickYamo/starthread)** - [satellite networks, simulation, orbital mechanics, data visualization] - is a Starlink simulator in your browser. Pick any place on Earth and see whether satellites can reach it, how much of the local demand they can carry, and how stable the connection will be.

🚐 **[depot-twin](https://github.com/yannickYamo/depot-twin)** - [machine learning, fleet management, simulation, UI design] - is a digital twin of a robotaxi depot on a real East Oakland parcel that tells you how many vehicles one site's grid connection can carry, what breaks first as the fleet grows, and which charging rules get the most from its power.

⚡ **[MotionSim](https://github.com/yannickYamo/MotionSim)** - [power electronics, motor drives, control, simulation, MCP] - lets engineers compare power transistors, simulate how hot a motor drive gets under load and export the control algorithm as C code.

### Product and growth

🧭 **[StratOS](https://getstratos.ai)** - [AI agents, product strategy, go-to-market, SaaS] - helps early-stage teams decide who to sell to, what to say, what to charge and what to build next. Their agents read those decisions before building anything. Each decision spells out what would prove it wrong, and StratOS flags it when that happens.

🔌 **[StratOS MCP](https://github.com/yannickYamo/stratos-mcp)** connects coding agents to decisions a team has already made about buyers, pricing and product bets. The agent can see what changed before it starts building.

🧰 **[skills](https://github.com/yannickYamo/skills)** - [AI skills, product strategy, go-to-market, Claude Code] - is a set of AI skills for Claude Code covering product marketing, strategy and go-to-market. Each skill includes the questions and templates I use with product teams.

### Experiments and education

📐 **[Underneath](https://github.com/yannickYamo/underneath)** - [interactive mathematics, data visualization, React, signal processing, machine learning] - interactive explainers for five everyday algorithms and apps: interact with them and watch the math recompute live, from song recognition and PageRank to image compression, tracking through occlusion, and a small neural network. [Runs in your browser](https://yannickyamo.github.io/underneath/).

🕯️ **[Epitaph](https://github.com/yannickYamo/epitaph)** - [generative art, edge AI, embedded systems, Raspberry Pi] - is an art installation where a language model runs on a small computer that I take away from it piece by piece while it's still thinking, until it dies and a new one is born. You get to watch how much of what a mind says comes from the mind, and how much from the machine shrinking around it.

## How I lead product and marketing

I’ve built product teams from scratch, coached product leaders and led launches. When a team proposes a feature, I start by asking what problem it solves for users and how we’ll know it helped.

I write about [finding the first market for a technical product](https://yannickmaurice.substack.com/p/building-a-bullet-proof-b2b-product) and [the early work worth doing by hand](https://yannickmaurice.substack.com/p/do-things-that-dont-scale-a-strategic).
