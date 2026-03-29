# Task 1.2 — Advanced Prompt Engineering

## Prompt 1: Social Media Post
**Original:** "Write a social media post for our new shoe brand."

### Rewritten Prompt
```text
Act as a Senior Social Media Strategist for an athletic lifestyle brand. 
Your goal is to write a high-engagement Instagram post for our new sneaker line, 'Velocity X'. 

Target Audience: Urban runners and style-conscious Gen-Z.
Key Features: Carbon-fiber plate for speed, recycled ocean plastic upper, vibrant neon accents.
Tone: Energetic, bold, and eco-conscious.

Please structure the post as follows:
1. Hook: A punchy opening line that stops the scroll.
2. Body: Explain the 'speed meets sustainability' value proposition in 2-3 sentences using emojis.
3. CTA: Invite users to click the link in bio for a 15% early-bird discount.
4. Hashtags: 5 relevant, non-spammy hashtags.

Few-shot example:
"Run faster, live lighter. 🌊👟 The Velocity X combines elite performance with 100% recycled materials. Because saving the planet shouldn't slow you down. Get 15% off today! Link in bio. #SustainableSpeed #VelocityX"
```

### Techniques Used
1. **Role Assignment:** Assigned the persona of a "Senior Social Media Strategist" to guide the LLM's expertise level and strategic focus.
2. **Contextual Enrichment:** Provided specific details about the brand ('Velocity X'), features (carbon-fiber, recycled plastic), and target audience (Gen-Z urban runners) to ground the output.
3. **Structured Constraints:** Explicitly defined the output sections (Hook, Body, CTA, Hashtags) to ensure consistency and utility.
4. **Few-Shot Prompting:** Included a high-quality example to demonstrate the desired tone, formatting, and brevity.
5. **Tone Calibration:** Specified a clear personality (Energetic, bold, eco-conscious) to avoid generic corporate speak.

### Before/After Comparison (Prompt 1)
| Before (Original) | After (Rewritten) |
| :--- | :--- |
| "Check out our new shoes! They are very comfortable and look great on everyone. Buy them now on our website." | "Stop running in the past. ⚡️👟 The Velocity X is here to bridge the gap between peak performance and planet-first design. Built with carbon-fiber plates and recycled ocean plastic, it's the fastest way to make an impact. Grab yours with 15% off at the link in our bio! #SustainableSpeed #VelocityX #GenZRunners #EcoElite #RunTheFuture" |

---

## Prompt 2: Creative Ad Copy
**Original:** "Make our ad copy more creative."

### Rewritten Prompt
```text
I want you to use the 'Synectics' creativity technique to rewrite the following ad copy for 'CloudCoffee', a premium instant espresso brand.

Original Copy: "CloudCoffee is fast to make and tastes like real cafe espresso."

Step-by-Step Task:
1. Direct Analogy: Compare the experience of drinking CloudCoffee to an unrelated, high-quality experience (e.g., listening to a symphony, driving a luxury car).
2. Personal Analogy: Describe how a single bean 'feels' when it is transformed into a cloud of flavor.
3. Resulting Copy: Synthesize these analogies into a 3-sentence ad copy that feels sophisticated and ethereal.

Tone: Premium, sensory-focused, slightly mysterious.
```

### Techniques Used
1. **Chain-of-Thought (CoT):** Broke the task into logical steps (Analogy building -> Synthesis) to force deeper reasoning before generating the final copy.
2. **Specific Creativity Framework:** Employed the 'Synectics' technique (connecting unrelated things) to steer the LLM away from clichés.
3. **Sensory Constraints:** Directed the LLM to focus on sensory details and an "ethereal" feel to ensure the "creative" request translates into high-quality imagery.

---

## Prompt 3: Campaign Brief Summary
**Original:** "Summarize this campaign brief."

### Rewritten Prompt
```text
Analyze the provided campaign brief and generate an executive summary for a busy Marketing Director.

Brief Text: [INSERT BRIEF HERE]

Focus your summary strictly on these four pillars:
- Core Objective: What is the #1 success metric?
- Audience Insights: Who are we targeting and what is their primary pain point?
- Strategic Lever: What is the unique value proposition that will win them over?
- Execution Risks: Identify 2 potential bottlenecks or brand safety concerns.

Format: Use a bulleted list. Limit the entire summary to under 200 words. Do not include fluff or introductory phrases.
```

### Techniques Used
1. **Stakeholder Persona:** Defined the recipient (Marketing Director) to set the appropriate information density and professional tone.
2. **Negative Constraints:** Explicitly forbade "fluff" and "introductory phrases" to ensure a concise, high-signal-to-noise output.
3. **Thematic Extraction:** Instead of a generic summary, forced the LLM to categorize findings into "Pillars" (Objectives, Risks, etc.), ensuring all critical business data is captured.
