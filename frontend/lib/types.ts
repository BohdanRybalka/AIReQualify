/**
 * TypeScript types matching backend schemas
 */

export interface Skill {
  id: string
  name: string
  description: string
  category: string
  complexity: string
  estimated_hours: number
  prerequisites: string[]
}

export interface Profession {
  id: string
  name: string
  description: string
  required_skills: Record<string, string> // skill_id -> level
  nice_to_have_skills: string[]
  industry: string
}

export interface SkillTransition {
  from_skill_id: string
  from_skill_name: string
  to_skill_id: string
  to_skill_name: string
  semantic_distance: number
  complexity_penalty: number
  estimated_time_weeks: number
  combined_weight: number
  explanation?: string
}

export interface Milestone {
  position: number
  skills: string[]
  description: string
}

export interface LearningPath {
  id: string
  from_profession_id: string
  from_profession_name: string
  to_profession_id: string
  to_profession_name: string
  skill_sequence: string[]
  skill_details: Skill[]
  transitions: SkillTransition[]
  total_estimated_weeks: number
  total_cost: number
  semantic_coherence: number
  milestones: Milestone[]
}

export interface GraphNode {
  id: string
  label: string
  category: string
  complexity: string
}

export interface GraphEdge {
  source: string
  target: string
  weight: number
  similarity: number
}

export interface KnowledgeGraph {
  nodes: GraphNode[]
  edges: GraphEdge[]
  stats: {
    num_nodes: number
    num_edges: number
    avg_degree: number
    is_connected: boolean
  }
}

// React Flow types
export interface FlowNode {
  id: string
  type?: string
  position: { x: number; y: number }
  data: {
    label: string
    category: string
    complexity: string
    isInPath?: boolean
    isStart?: boolean
    isGoal?: boolean
  }
}

export interface FlowEdge {
  id: string
  source: string
  target: string
  animated?: boolean
  style?: React.CSSProperties
  label?: string
  data?: {
    weight: number
    similarity: number
    isInPath?: boolean
  }
}
