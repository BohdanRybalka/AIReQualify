"use client"

import {
  Card,
  CardContent,
  CardDescription,
  CardHeader,
  CardTitle,
} from "@/components/ui/card"
import {
  RadarChart,
  PolarGrid,
  PolarAngleAxis,
  PolarRadiusAxis,
  Radar,
  Legend,
  ResponsiveContainer,
} from "recharts"
import { Badge } from "@/components/ui/badge"
import type { LearningPath } from "@/lib/types"

interface SkillRadarChartProps {
  learningPath: LearningPath | null
}

export default function SkillRadarChart({ learningPath }: SkillRadarChartProps) {
  if (!learningPath) {
    return (
      <Card>
        <CardHeader>
          <CardTitle>Skills Analysis</CardTitle>
          <CardDescription>
            Radar chart comparing current vs target skill profile
          </CardDescription>
        </CardHeader>
        <CardContent className="flex items-center justify-center h-64">
          <p className="text-sm text-muted-foreground">
            No learning path selected
          </p>
        </CardContent>
      </Card>
    )
  }

  // Group skills by category
  const categoryMap = new Map<string, number>()

  learningPath.skill_details.forEach((skill) => {
    const count = categoryMap.get(skill.category) || 0
    categoryMap.set(skill.category, count + 1)
  })

  // Convert to chart data
  const chartData = Array.from(categoryMap.entries()).map(([category, count]) => ({
    category: category.replace("_", " ").toUpperCase(),
    skills: count,
    max: Math.max(...Array.from(categoryMap.values())) + 2, // For scale
  }))

  // Calculate skill distribution
  const totalSkills = learningPath.skill_details.length
  const categoryStats = chartData.map((item) => ({
    ...item,
    percentage: ((item.skills / totalSkills) * 100).toFixed(0),
  }))

  return (
    <Card>
      <CardHeader>
        <CardTitle>Skills Analysis</CardTitle>
        <CardDescription>
          Distribution of skills across categories in your learning path
        </CardDescription>
      </CardHeader>
      <CardContent>
        <div className="h-[350px]">
          <ResponsiveContainer width="100%" height="100%">
            <RadarChart data={chartData}>
              <PolarGrid />
              <PolarAngleAxis
                dataKey="category"
                tick={{ fill: "currentColor", fontSize: 11 }}
              />
              <PolarRadiusAxis angle={90} domain={[0, "auto"]} />
              <Radar
                name="Skills Required"
                dataKey="skills"
                stroke="#3b82f6"
                fill="#3b82f6"
                fillOpacity={0.6}
              />
              <Legend />
            </RadarChart>
          </ResponsiveContainer>
        </div>

        {/* Category Breakdown */}
        <div className="mt-6 space-y-3">
          <h4 className="text-sm font-medium">Category Breakdown</h4>
          <div className="grid grid-cols-2 gap-2">
            {categoryStats.map((stat) => (
              <div
                key={stat.category}
                className="flex items-center justify-between p-2 rounded-md border"
              >
                <span className="text-xs font-medium truncate">
                  {stat.category}
                </span>
                <Badge variant="secondary" className="ml-2">
                  {stat.skills} ({stat.percentage}%)
                </Badge>
              </div>
            ))}
          </div>
        </div>

        {/* Additional Stats */}
        <div className="mt-6 p-4 rounded-lg bg-muted space-y-2">
          <div className="flex justify-between text-sm">
            <span className="text-muted-foreground">Total Skills:</span>
            <span className="font-medium">{totalSkills}</span>
          </div>
          <div className="flex justify-between text-sm">
            <span className="text-muted-foreground">Categories:</span>
            <span className="font-medium">{chartData.length}</span>
          </div>
          <div className="flex justify-between text-sm">
            <span className="text-muted-foreground">Avg. per Category:</span>
            <span className="font-medium">
              {(totalSkills / chartData.length).toFixed(1)}
            </span>
          </div>
        </div>
      </CardContent>
    </Card>
  )
}
