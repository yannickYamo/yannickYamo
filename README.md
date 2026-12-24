# Yannick Maurice

**I'm a product leader and engineer in San Francisco working across AI, robotics and physical infrastructure.**

I've worked on motor control, LiDAR perception, battery intelligence, electric mobility, distributed energy and space awareness.

Today I build open-source products to investigate some of the hardest questions in applied AI.

- How do we know a new model is better for existing customers?
- How can an AI agent show the evidence behind its decisions?
- What happens when a learned system encounters conditions it wasn't prepared for?
- How do we make sophisticated technology feel effortless to use?

My projects include working software, reproducible experiments, engineering decisions and the results that helped me take the right decisions.

## Portfolio

✍️ **[Atelier](https://github.com/yannickYamo/atelier)** - [agentic systems, LLM evaluation, developer tools, CLI] - learns what good writing means to you from the pieces you admire, then writes new ones that way, at scale. Before it starts, it makes sure it has your context, so it gets both the substance and the form right. Blog posts, product requirement docs, contracts, release notes: anything a team writes often and wants to sound like itself.

🧾 **[receipts](https://github.com/yannickYamo/receipts)** - [AI safety, fact verification, evals, Python] - is a guard for AI agents that research the web: every claim carries a quote from a page that code fetched, or it gets cut. You can repeat what an agent tells you without redoing the research, and every cut is listed with its reason.

🔁 **[Faultdeck](https://github.com/yannickYamo/faultdeck)** - [AI agents, reliability, evals, fault injection] - checks whether an AI agent repeated an action it had already completed, such as charging a customer twice after a timeout. It compares what the agent did with what the payment or booking system recorded, and blocks a release that causes duplicates.

🦆 **[Aftermath](https://github.com/yannickYamo/Aftermath)** - [robotics, reinforcement learning, simulation, fleet deployment] - lets you knock a walking robot off balance, rewind the fall, train a controller and decide whether to roll it out across a simulated fleet. In one test, my update finished six more walks out of 80. I kept the old controller. The update had lost seven walks the robot used to finish.

🚐 **[depot-twin](https://github.com/yannickYamo/depot-twin)** - [machine learning, fleet management, simulation, UI design] - is a digital twin of a robotaxi depot on a real East Oakland parcel that tells you how many vehicles one site's grid connection can carry, what breaks first as the fleet grows, and which charging rules get the most from its power.

🛰️ **[StarThread](https://github.com/yannickYamo/starthread)** - [satellite networks, simulation, orbital mechanics, data visualization] - is a Starlink simulator that runs in your browser. Pick any place on Earth to see which satellites are overhead, how much of the local demand they can carry, and when the connection hands over. In my France run every area had a satellite in view, yet the model could serve only 5.8% of the requested traffic once neighbouring countries competed for the same beams.

⚡ **[MotionSim](https://github.com/yannickYamo/MotionSim)** - [power electronics, motor drives, control, simulation, MCP] - The open-source digital lab for power electronics. From idea to PCB, design, simulate and optimize motor drives and power converters with AI-assisted engineering, interactive digital twins and virtual experiments.

🕯️ **[Epitaph](https://github.com/yannickYamo/epitaph)** - [generative art, edge AI, embedded systems, Raspberry Pi] - is an art installation where a language model runs on a small computer that I take away from it piece by piece while it's still thinking, until it dies and a new one is born. You get to watch how much of what a mind says comes from the mind, and how much from the machine shrinking around it.

📐 **[Underneath](https://github.com/yannickYamo/underneath)** - [interactive mathematics, data visualization, React, signal processing, machine learning] - interactive explainers for five everyday algorithms and apps: interact with them and watch the math recompute live, from song recognition and PageRank to image compression, tracking through occlusion, and a small neural network. [Runs in your browser](https://yannickyamo.github.io/underneath/).

🐶 **[Pomeranian](https://github.com/yannickYamo/pomeranian)** - [product design, UX, design agent, software factories, coding agents] - gives any agent that builds software the judgment of a great product designer and the craft of a great front-end engineer. It starts from your customer and puts the answer they came for first, on a new product or on one that already exists: it reads a front end in a real browser, fixes the journey, then the look, and only ships what a great product team would. [Watch 20 seconds of it](https://github.com/yannickYamo/pomeranian/blob/main/assets/before-after.mp4).

🧰 **[skills](https://github.com/yannickYamo/skills)** - [AI skills, product strategy, go-to-market, Claude Code] - is a set of AI skills for Claude Code covering product marketing, strategy and go-to-market. You get an agent that does that work the way a senior operator would, from the first run.

🧭 **[StratOS](https://getstratos.ai)** - [AI agents, product strategy, go-to-market, SaaS] - helps early-stage teams decide who to sell to, what to say, what to charge and what to build next. Their agents read those decisions before building anything. Each decision spells out what would prove it wrong, and StratOS flags it when that happens.

## How I think

Models are getting cheaper at everything you can verify, so the scarce skill is judgment and how to delight your users: knowing what to emphasize, what to ignore, and which technically correct answer you'd never ship. Agents now produce more than anyone can read, and they can't own the outcome. So my job is to define what "done" looks like, encode it in types, lints, and tests wherever I can, and review the evidence instead of every diff. That is how I reach speed and quality. 

Hardware taught me you can't hide behind iteration. You have to understand a thing all the way down to build it simply and focus first on outcomes. 
