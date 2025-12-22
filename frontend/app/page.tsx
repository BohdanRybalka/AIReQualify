"use client"

import { useState } from "react"
import ProfessionSelector from "@/components/ProfessionSelector"
import GraphVisualization from "@/components/GraphVisualization"
import PathDetails from "@/components/PathDetails"
import SkillRadarChart from "@/components/SkillRadarChart"
import { Button } from "@/components/ui/button"
import { Badge } from "@/components/ui/badge"
import { GraduationCap, Github, BookOpen } from "lucide-react"
import api from "@/lib/api"
import type { LearningPath } from "@/lib/types"

export default function Home() {
  const [learningPath, setLearningPath] = useState<LearningPath | null>(null)
  const [isLoading, setIsLoading] = useState(false)
  const [error, setError] = useState<string | null>(null)

  const handleFindPath = async (fromId: string, toId: string) => {
    try {
      setIsLoading(true)
      setError(null)

      const path = await api.findLearningPath(fromId, toId)
      setLearningPath(path)
    } catch (err) {
      console.error("Failed to find path:", err)
      setError(
        err instanceof Error
          ? err.message
          : "Failed to find learning path. Please try again."
      )
    } finally {
      setIsLoading(false)
    }
  }

  return (
    <div className="min-h-screen bg-gradient-to-b from-background to-muted/20">
      {/* Header */}
      <header className="border-b bg-background/95 backdrop-blur supports-[backdrop-filter]:bg-background/60">
        <div className="container mx-auto px-4 py-4">
          <div className="flex items-center justify-between">
            <div className="flex items-center gap-3">
              <div className="p-2 rounded-lg bg-primary text-primary-foreground">
                <GraduationCap className="h-6 w-6" />
              </div>
              <div>
                <h1 className="text-2xl font-bold">
                  Intelligent Reskilling Pathfinder
                </h1>
                <p className="text-sm text-muted-foreground">
                  AI-Powered Career Transition Planning
                </p>
              </div>
            </div>

            <div className="flex items-center gap-2">
              <Badge variant="outline" className="hidden sm:flex">
                Vector Space + Graph Theory
              </Badge>
              <Button variant="ghost" size="icon" asChild>
                <a
                  href="https://github.com/yourusername/reskilling-pathfinder"
                  target="_blank"
                  rel="noopener noreferrer"
                  aria-label="GitHub"
                >
                  <Github className="h-5 w-5" />
                </a>
              </Button>
            </div>
          </div>
        </div>
      </header>

      {/* Main Content */}
      <main className="container mx-auto px-4 py-8">
        {/* Introduction Banner */}
        {!learningPath && (
          <div className="mb-8 p-6 rounded-lg border bg-card">
            <div className="flex items-start gap-4">
              <div className="p-3 rounded-lg bg-primary/10">
                <BookOpen className="h-6 w-6 text-primary" />
              </div>
              <div className="flex-1">
                <h2 className="text-lg font-semibold mb-2">
                  Welcome to Intelligent Reskilling Pathfinding
                </h2>
                <p className="text-sm text-muted-foreground mb-4">
                  This system uses cutting-edge AI to help you plan your career
                  transition. By combining{" "}
                  <span className="font-medium text-foreground">
                    Vector Space Models
                  </span>{" "}
                  for semantic understanding and{" "}
                  <span className="font-medium text-foreground">
                    Graph Theory
                  </span>{" "}
                  for optimal pathfinding, we create personalized learning
                  trajectories.
                </p>
                <div className="flex flex-wrap gap-2">
                  <Badge variant="secondary">A* Algorithm</Badge>
                  <Badge variant="secondary">Sentence Transformers</Badge>
                  <Badge variant="secondary">NetworkX</Badge>
                  <Badge variant="secondary">Multi-Objective Optimization</Badge>
                </div>
              </div>
            </div>
          </div>
        )}

        {/* Error Message */}
        {error && (
          <div className="mb-6 p-4 rounded-lg border border-destructive/50 bg-destructive/10 text-destructive">
            <p className="text-sm font-medium">{error}</p>
          </div>
        )}

        {/* Main Grid Layout */}
        <div className="grid grid-cols-1 lg:grid-cols-12 gap-6">
          {/* Left Sidebar: Profession Selector */}
          <div className="lg:col-span-3">
            <ProfessionSelector
              onFindPath={handleFindPath}
              isLoading={isLoading}
            />
          </div>

          {/* Center: Graph Visualization */}
          <div className="lg:col-span-6">
            <GraphVisualization learningPath={learningPath} />
          </div>

          {/* Right Sidebar: Path Details */}
          <div className="lg:col-span-3">
            <PathDetails learningPath={learningPath} />
          </div>
        </div>

        {/* Bottom Section: Radar Chart (if path exists) */}
        {learningPath && (
          <div className="mt-6">
            <SkillRadarChart learningPath={learningPath} />
          </div>
        )}
      </main>

      {/* Footer */}
      <footer className="mt-12 border-t bg-background/95 backdrop-blur supports-[backdrop-filter]:bg-background/60">
        <div className="container mx-auto px-4 py-6">
          <div className="flex flex-col sm:flex-row items-center justify-between gap-4 text-sm text-muted-foreground">
            <p>
              Master's Thesis Project - Computer Science • 2024/2025
            </p>
            <p>
              Powered by{" "}
              <span className="font-medium text-foreground">
                FastAPI + Next.js + React Flow
              </span>
            </p>
          </div>
        </div>
      </footer>
    </div>
  )
}
