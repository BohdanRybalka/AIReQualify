"use client"

import {
  Card,
  CardContent,
  CardDescription,
  CardHeader,
  CardTitle,
} from "@/components/ui/card"
import { Badge } from "@/components/ui/badge"
import {
  Clock,
  TrendingUp,
  Target,
  CheckCircle2,
  ArrowRight,
} from "lucide-react"
import {
  formatDuration,
  formatCoherence,
  getCoherenceQuality,
  getCategoryColor,
} from "@/lib/utils"
import type { LearningPath } from "@/lib/types"

interface PathDetailsProps {
  learningPath: LearningPath | null
}

export default function PathDetails({ learningPath }: PathDetailsProps) {
  if (!learningPath) {
    return (
      <Card className="h-full">
        <CardHeader>
          <CardTitle>Learning Path Details</CardTitle>
          <CardDescription>
            Select professions and find a path to see details here
          </CardDescription>
        </CardHeader>
        <CardContent className="flex items-center justify-center h-64">
          <div className="text-center text-muted-foreground">
            <Target className="h-12 w-12 mx-auto mb-3 opacity-50" />
            <p className="text-sm">No path selected</p>
          </div>
        </CardContent>
      </Card>
    )
  }

  const coherenceQuality = getCoherenceQuality(learningPath.semantic_coherence)

  return (
    <Card className="h-full">
      <CardHeader>
        <CardTitle>Learning Path Details</CardTitle>
        <CardDescription>
          {learningPath.from_profession_name} → {learningPath.to_profession_name}
        </CardDescription>
      </CardHeader>
      <CardContent className="space-y-6">
        {/* Key Metrics */}
        <div className="grid grid-cols-2 gap-4">
          <div className="space-y-1">
            <div className="flex items-center text-sm text-muted-foreground">
              <Clock className="h-4 w-4 mr-1" />
              Duration
            </div>
            <div className="text-2xl font-bold">
              {formatDuration(learningPath.total_estimated_weeks)}
            </div>
          </div>

          <div className="space-y-1">
            <div className="flex items-center text-sm text-muted-foreground">
              <TrendingUp className="h-4 w-4 mr-1" />
              Coherence
            </div>
            <div className="flex items-baseline gap-2">
              <div className="text-2xl font-bold">
                {formatCoherence(learningPath.semantic_coherence)}
              </div>
              <Badge
                variant="outline"
                className={coherenceQuality.color}
              >
                {coherenceQuality.label}
              </Badge>
            </div>
          </div>
        </div>

        {/* Skills Gap */}
        <div className="space-y-2">
          <div className="flex items-center justify-between">
            <h4 className="text-sm font-medium">Skills to Acquire</h4>
            <Badge variant="secondary">
              {learningPath.skill_sequence.length} skills
            </Badge>
          </div>
          <div className="text-xs text-muted-foreground">
            Path cost: {learningPath.total_cost.toFixed(3)} (lower is better)
          </div>
        </div>

        {/* Learning Steps */}
        <div className="space-y-3">
          <h4 className="text-sm font-medium">Learning Steps</h4>
          <div className="space-y-2 max-h-[400px] overflow-y-auto pr-2">
            {learningPath.skill_details.map((skill, index) => (
              <div
                key={skill.id}
                className="flex items-start gap-3 p-3 rounded-lg bg-muted/50 hover:bg-muted transition-colors"
              >
                <div className="flex-shrink-0 mt-0.5">
                  <div className="flex items-center justify-center w-6 h-6 rounded-full bg-primary text-primary-foreground text-xs font-bold">
                    {index + 1}
                  </div>
                </div>
                <div className="flex-1 min-w-0">
                  <div className="flex items-center gap-2 mb-1">
                    <h5 className="text-sm font-medium">{skill.name}</h5>
                    <Badge
                      variant="outline"
                      className={`text-xs ${getCategoryColor(skill.category)}`}
                    >
                      {skill.category.replace("_", " ")}
                    </Badge>
                  </div>
                  <p className="text-xs text-muted-foreground line-clamp-2">
                    {skill.description}
                  </p>
                  <div className="flex items-center gap-3 mt-2 text-xs text-muted-foreground">
                    <span className="flex items-center">
                      <Clock className="h-3 w-3 mr-1" />
                      {skill.estimated_hours}h
                    </span>
                    <span className="capitalize">{skill.complexity}</span>
                  </div>
                </div>
              </div>
            ))}
          </div>
        </div>

        {/* Milestones */}
        {learningPath.milestones.length > 0 && (
          <div className="space-y-3">
            <h4 className="text-sm font-medium">Milestones</h4>
            <div className="space-y-2">
              {learningPath.milestones.map((milestone, index) => (
                <div
                  key={index}
                  className="flex items-start gap-2 p-2 rounded-md border"
                >
                  <CheckCircle2 className="h-4 w-4 text-green-600 mt-0.5 flex-shrink-0" />
                  <div className="text-sm">
                    <p className="font-medium">{milestone.description}</p>
                    <p className="text-xs text-muted-foreground">
                      {milestone.skills.length} skills completed
                    </p>
                  </div>
                </div>
              ))}
            </div>
          </div>
        )}

        {/* Transitions Summary */}
        {learningPath.transitions.length > 0 && (
          <div className="space-y-2 pt-4 border-t">
            <h4 className="text-sm font-medium">Key Transitions</h4>
            <div className="text-xs text-muted-foreground space-y-1">
              {learningPath.transitions.slice(0, 3).map((transition, index) => (
                <div key={index} className="flex items-center gap-1">
                  <span className="truncate">{transition.from_skill_name}</span>
                  <ArrowRight className="h-3 w-3 flex-shrink-0" />
                  <span className="truncate">{transition.to_skill_name}</span>
                  <span className="text-muted-foreground/60">
                    ({transition.estimated_time_weeks.toFixed(1)}w)
                  </span>
                </div>
              ))}
              {learningPath.transitions.length > 3 && (
                <p className="text-muted-foreground/60 italic">
                  +{learningPath.transitions.length - 3} more transitions
                </p>
              )}
            </div>
          </div>
        )}
      </CardContent>
    </Card>
  )
}
