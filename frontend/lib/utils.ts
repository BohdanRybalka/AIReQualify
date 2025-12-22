import { type ClassValue, clsx } from "clsx"
import { twMerge } from "tailwind-merge"

export function cn(...inputs: ClassValue[]) {
  return twMerge(clsx(inputs))
}

/**
 * Get color class for skill category
 */
export function getCategoryColor(category: string): string {
  const colorMap: Record<string, string> = {
    programming: "bg-blue-500",
    testing: "bg-green-500",
    data_science: "bg-purple-500",
    cloud_infrastructure: "bg-orange-500",
    databases: "bg-cyan-500",
    devops: "bg-red-500",
    tools: "bg-yellow-500",
    domain_knowledge: "bg-pink-500",
    soft_skills: "bg-indigo-500",
  }

  return colorMap[category] || "bg-gray-500"
}

/**
 * Get border color for skill category
 */
export function getCategoryBorderColor(category: string): string {
  const colorMap: Record<string, string> = {
    programming: "border-blue-500",
    testing: "border-green-500",
    data_science: "border-purple-500",
    cloud_infrastructure: "border-orange-500",
    databases: "border-cyan-500",
    devops: "border-red-500",
    tools: "border-yellow-500",
    domain_knowledge: "border-pink-500",
    soft_skills: "border-indigo-500",
  }

  return colorMap[category] || "border-gray-500"
}

/**
 * Format weeks to human-readable string
 */
export function formatDuration(weeks: number): string {
  if (weeks < 4) {
    return `${weeks.toFixed(1)} weeks`
  }
  const months = (weeks / 4).toFixed(1)
  return `${months} months (${weeks.toFixed(0)} weeks)`
}

/**
 * Format coherence score to percentage
 */
export function formatCoherence(coherence: number): string {
  return `${(coherence * 100).toFixed(0)}%`
}

/**
 * Get coherence quality label
 */
export function getCoherenceQuality(coherence: number): {
  label: string
  color: string
} {
  if (coherence >= 0.7) {
    return { label: "Excellent", color: "text-green-600" }
  } else if (coherence >= 0.5) {
    return { label: "Good", color: "text-blue-600" }
  } else if (coherence >= 0.3) {
    return { label: "Moderate", color: "text-yellow-600" }
  } else {
    return { label: "Challenging", color: "text-red-600" }
  }
}
