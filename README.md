# Yannick Maurice

**I’m an engineer and product leader interested in how AI learns, reasons and acts in the world.**

I build AI agents, train robot controllers in simulation and design experiments to catch failures that better average scores can hide.

I came to AI through motor control, LiDAR perception, EV charging, virtual power plants and satellite networks.

[All projects](#portfolio) · [Engineering guides and templates](ai-product-engineering/README.md) · [Writing on product and growth](https://yannickmaurice.substack.com/)

<table>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/yannickYamo/depot-twin"><strong>Depot Twin</strong></a> · Fleet operations and ML forecasting<br>
<a href="https://github.com/yannickYamo/depot-twin"><img width="100%" src="gallery/depot.png" alt="Robotaxi depot simulation"></a>
<p><strong>Can a fleet grow without a grid upgrade?</strong></p>
<p>Changing dispatch let the simulated depot serve <strong>650 robotaxis instead of 550</strong>. At 500, a fixed charging schedule cost less than the ML forecast-based plan.</p>
<a href="ai-product-engineering/physical-ai/depot-capacity/README.md">Compare dispatch rules</a>
</td>
<td width="50%" valign="top">
<a href="https://github.com/yannickYamo/Aftermath"><strong>Aftermath</strong></a> · Robotics and policy evaluation<br>
<a href="https://github.com/yannickYamo/Aftermath"><img width="100%" src="gallery/robot.png" alt="Simulated robot on a factory route"></a>
<p><strong>Which robots would get worse after an update?</strong></p>
<p>Across 80 simulated walks, the new controller fixed 13 failures but <strong>broke seven previously successful walks</strong>. I held the release.</p>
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

[AI and developer tools](#ai-and-developer-tools) · [Robotics, space and infrastructure](#robotics-space-and-infrastructure) · [Product and growth](#product-and-growth) · [Experiments and education](#experiments-and-education)

### AI and developer tools

🔁 **[Faultdeck](https://github.com/yannickYamo/faultdeck)** - [AI agents, reliability, evals, fault injection] - checks whether an AI agent repeated an action it had already completed, such as charging a customer twice after a timeout. It compares what the agent did with what the payment or booking system recorded, and blocks a release that causes duplicates.

✍️ **[Atelier](https://github.com/yannickYamo/atelier)** - [agentic systems, LLM evaluation, developer tools, CLI] - learns what good writing means to you from the pieces you admire, then writes new ones that way, at scale. Before it starts, it makes sure it has your context, so it gets both the substance and the form right. Blog posts, product requirement docs, contracts, release notes: anything a team writes often and wants to sound like itself.

🧾 **[receipts](https://github.com/yannickYamo/receipts)** - [AI safety, fact verification, evals, Python] - is a guard for AI agents that research the web: every claim carries a quote from a page that code fetched, or it gets cut. You can repeat what an agent tells you without redoing the research, and every cut is listed with its reason.

🐶 **[Pomeranian](https://github.com/yannickYamo/pomeranian)** - [product design, UX, design agent, software factories, coding agents] - gives any agent that builds software the judgment of a great product designer and the craft of a great front-end engineer. It starts from your customer and puts the answer they came for first, on a new product or on one that already exists: it reads a front end in a real browser, fixes the journey, then the look, and only ships what a great product team would. [Watch 20 seconds of it](https://github.com/yannickYamo/pomeranian/blob/main/assets/before-after.mp4).

### Robotics, space and infrastructure

🦆 **[Aftermath](https://github.com/yannickYamo/Aftermath)** - [robotics, reinforcement learning, simulation, fleet deployment] - lets you knock a walking robot off balance, rewind the fall, train a controller and decide whether to roll it out across a simulated fleet. In one test, my update finished six more walks out of 80. I kept the old controller. The update had lost seven walks the robot used to finish.

🛰️ **[StarThread](https://github.com/yannickYamo/starthread)** - [satellite networks, simulation, orbital mechanics, data visualization] - is a Starlink simulator in your browser. Pick any place on Earth and see whether satellites can reach it, how much of the local demand they can carry, and how stable the connection will be.

🚐 **[depot-twin](https://github.com/yannickYamo/depot-twin)** - [machine learning, fleet management, simulation, UI design] - is a digital twin of a robotaxi depot on a real East Oakland parcel that tells you how many vehicles one site's grid connection can carry, what breaks first as the fleet grows, and which charging rules get the most from its power.

⚡ **[MotionSim](https://github.com/yannickYamo/MotionSim)** - [power electronics, motor drives, control, simulation, MCP] - The open-source digital lab for power electronics. From idea to PCB, design, simulate and optimize motor drives and power converters with AI-assisted engineering, interactive digital twins and virtual experiments.

### Product and growth

🧭 **[StratOS](https://getstratos.ai)** - [AI agents, product strategy, go-to-market, SaaS] - helps early-stage teams decide who to sell to, what to say, what to charge and what to build next. Their agents read those decisions before building anything. Each decision spells out what would prove it wrong, and StratOS flags it when that happens.

🔌 **[StratOS MCP](https://github.com/yannickYamo/stratos-mcp)** connects coding agents to decisions a team has already made about buyers, pricing and product bets. The agent can see what changed before it starts building.

🧰 **[skills](https://github.com/yannickYamo/skills)** - [AI skills, product strategy, go-to-market, Claude Code] - is a set of AI skills for Claude Code covering product marketing, strategy and go-to-market. You get an agent that does that work the way a senior operator would, from the first run.

### Experiments and education

📐 **[Underneath](https://github.com/yannickYamo/underneath)** - [interactive mathematics, data visualization, React, signal processing, machine learning] - interactive explainers for five everyday algorithms and apps: interact with them and watch the math recompute live, from song recognition and PageRank to image compression, tracking through occlusion, and a small neural network. [Runs in your browser](https://yannickyamo.github.io/underneath/).

🕯️ **[Epitaph](https://github.com/yannickYamo/epitaph)** - [generative art, edge AI, embedded systems, Raspberry Pi] - is an art installation where a language model runs on a small computer that I take away from it piece by piece while it's still thinking, until it dies and a new one is born. You get to watch how much of what a mind says comes from the mind, and how much from the machine shrinking around it.

## How I lead product and marketing

I’ve built product teams from scratch, coached product leaders and led launches. I ask the same question in a design review as I do in a sales meeting. **Why would a customer switch?**

I write about [finding the first market for a technical product](https://yannickmaurice.substack.com/p/building-a-bullet-proof-b2b-product) and [the early work worth doing by hand](https://yannickmaurice.substack.com/p/do-things-that-dont-scale-a-strategic).
