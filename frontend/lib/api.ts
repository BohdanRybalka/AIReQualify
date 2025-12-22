/**
 * API Client for FastAPI backend
 *
 * All API calls are proxied through Next.js to avoid CORS issues
 * /api/backend/* -> http://localhost:8000/api/v1/*
 */

import axios, { AxiosInstance } from 'axios'
import {
  Skill,
  Profession,
  LearningPath,
  KnowledgeGraph,
} from './types'

class APIClient {
  private client: AxiosInstance

  constructor() {
    this.client = axios.create({
      baseURL: '/api/backend',
      headers: {
        'Content-Type': 'application/json',
      },
      timeout: 30000, // 30 seconds (graph building can take time)
    })
  }

  // ==================== Skills ====================

  /**
   * Get all skills
   */
  async getSkills(): Promise<Skill[]> {
    const response = await this.client.get<{ skills: Skill[]; total: number }>(
      '/skills'
    )
    return response.data.skills
  }

  /**
   * Get skill by ID
   */
  async getSkill(id: string): Promise<Skill> {
    const response = await this.client.get<Skill>(`/skills/${id}`)
    return response.data
  }

  /**
   * Get skills by category
   */
  async getSkillsByCategory(category: string): Promise<Skill[]> {
    const response = await this.client.get<{ skills: Skill[]; total: number }>(
      `/skills/category/${category}`
    )
    return response.data.skills
  }

  // ==================== Professions ====================

  /**
   * Get all professions
   */
  async getProfessions(): Promise<Profession[]> {
    const response = await this.client.get<{
      professions: Profession[]
      total: number
    }>('/professions')
    return response.data.professions
  }

  /**
   * Get profession by ID
   */
  async getProfession(id: string): Promise<Profession> {
    const response = await this.client.get<Profession>(`/professions/${id}`)
    return response.data
  }

  // ==================== Pathfinding ====================

  /**
   * Find learning path between professions
   */
  async findLearningPath(
    fromProfessionId: string,
    toProfessionId: string,
    maxPathLength?: number
  ): Promise<LearningPath> {
    const response = await this.client.post<LearningPath>(
      '/pathfinding/find-path',
      {
        from_profession_id: fromProfessionId,
        to_profession_id: toProfessionId,
        max_path_length: maxPathLength,
      }
    )
    return response.data
  }

  /**
   * Find path between two skills
   */
  async findSkillPath(
    fromSkillId: string,
    toSkillId: string,
    maxPathLength?: number
  ): Promise<LearningPath> {
    const response = await this.client.post<LearningPath>(
      '/pathfinding/skill-path',
      {
        from_skill_id: fromSkillId,
        to_skill_id: toSkillId,
        max_path_length: maxPathLength,
      }
    )
    return response.data
  }

  /**
   * Get knowledge graph for visualization
   */
  async getKnowledgeGraph(): Promise<KnowledgeGraph> {
    const response = await this.client.get<KnowledgeGraph>('/pathfinding/graph')
    return response.data
  }
}

// Singleton instance
export const api = new APIClient()

// Export for use in components
export default api
