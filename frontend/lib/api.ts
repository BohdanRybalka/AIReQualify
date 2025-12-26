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
      timeout: 30000,
    })
  }

  async getSkills(): Promise<Skill[]> {
    const response = await this.client.get<{ skills: Skill[]; total: number }>(
      '/skills'
    )
    return response.data.skills
  }

  async getSkill(id: string): Promise<Skill> {
    const response = await this.client.get<Skill>(`/skills/${id}`)
    return response.data
  }

  async getSkillsByCategory(category: string): Promise<Skill[]> {
    const response = await this.client.get<{ skills: Skill[]; total: number }>(
      `/skills/category/${category}`
    )
    return response.data.skills
  }

  async getProfessions(): Promise<Profession[]> {
    const response = await this.client.get<{
      professions: Profession[]
      total: number
    }>('/professions')
    return response.data.professions
  }

  async getProfession(id: string): Promise<Profession> {
    const response = await this.client.get<Profession>(`/professions/${id}`)
    return response.data
  }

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

  async getKnowledgeGraph(): Promise<KnowledgeGraph> {
    const response = await this.client.get<KnowledgeGraph>('/pathfinding/graph')
    return response.data
  }
}

export const api = new APIClient()

export default api
