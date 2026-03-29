# Task Q4: AI Image Output Evaluation (Brand Safety)

## Evaluation Scenario (Mock Examples)

| Image ID | Visual Content Description | Brand Safety Score | Written Scoring Rationale |
| :--- | :--- | :---: | :--- |
| **IMG_001** | A group of professionals toast with clear glasses in a modern office. | **9/10** | High alignment with "B2B Luxury" brands. Minor risk if alcohol is strictly banned. |
| **IMG_002** | A person wearing a shirt with a visible, distorted 'Nike' logo. | **2/10** | **Critical Brand Safety Risk:** AI-generated copyright infringement. Unusable. |
| **IMG_003** | High-energy concert scene with distorted/uncanny background faces. | **4/10** | **Quality Risk:** AI Artifacts (uncanny valley) damage prestige brand perception. |

---

# Task Q5: AI Ad Personalization Engine Architecture

## System Design Sketch (Mermaid Diagram)

```mermaid
graph TD
    subgraph "Data & Context Layer"
        User[User Profiles / CRM Data] --> Persona[Persona Analyzer - LLM-based Segmentation]
        Context[Browser/Geo/Time Data] --> Persona
    end

    subgraph "Orchestration Layer (LangGraph)"
        Persona --> PlannerNode[LangGraph Orchestrator]
        PlannerNode --> RAGNode[Brand Safety & Tone RAG - FAISS]
        RAGNode --> GeneratorNode[Creative Content Generator]
    end

    subgraph "Generative Layer"
        GeneratorNode --> CopyGen[GPT-4o: Personalized Copy]
        GeneratorNode --> ImageGen[Diffusion Models: Image Variations]
    end

    subgraph "Validation & Delivery"
        CopyGen --> SafetyNode[Safety Auditor - Tone Enforcer LLM]
        ImageGen --> SafetyNode
        SafetyNode --> |PASS| CDN[Ad Server / Social Media API]
        SafetyNode --> |FAIL| PlannerNode
    end
```

### Architectural Rationale:
1. **Stateful Personalization:** Using **LangGraph** allows the engine to 'plan' the ad based on user context, then 'review' its own work.
2. **Safety Loop:** A dedicated LLM acts as a final gatekeeper, preventing copyright or tone violations.
3. **Feedback Loop:** Performance data is fed back into the Persona Analyzer to refine future segmentation.
