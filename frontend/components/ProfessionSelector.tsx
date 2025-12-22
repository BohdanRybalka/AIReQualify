"use client"

import { useEffect, useState } from "react"
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card"
import { Select } from "@/components/ui/select"
import { Button } from "@/components/ui/button"
import { Badge } from "@/components/ui/badge"
import { ArrowRight, Loader2 } from "lucide-react"
import api from "@/lib/api"
import type { Profession } from "@/lib/types"

interface ProfessionSelectorProps {
  onFindPath: (fromId: string, toId: string) => void
  isLoading?: boolean
}

export default function ProfessionSelector({
  onFindPath,
  isLoading = false,
}: ProfessionSelectorProps) {
  const [professions, setProfessions] = useState<Profession[]>([])
  const [fromProfession, setFromProfession] = useState<string>("")
  const [toProfession, setToProfession] = useState<string>("")
  const [loadingProfessions, setLoadingProfessions] = useState(true)

  // Load professions on mount
  useEffect(() => {
    async function loadProfessions() {
      try {
        const data = await api.getProfessions()
        setProfessions(data)

        // Set default selections (Manual QA -> Automation QA)
        if (data.length >= 2) {
          setFromProfession(data[0].id)
          setToProfession(data[1].id)
        }
      } catch (error) {
        console.error("Failed to load professions:", error)
      } finally {
        setLoadingProfessions(false)
      }
    }

    loadProfessions()
  }, [])

  const selectedFrom = professions.find((p) => p.id === fromProfession)
  const selectedTo = professions.find((p) => p.id === toProfession)

  const canFindPath = fromProfession && toProfession && fromProfession !== toProfession

  const handleFindPath = () => {
    if (canFindPath) {
      onFindPath(fromProfession, toProfession)
    }
  }

  if (loadingProfessions) {
    return (
      <Card>
        <CardContent className="pt-6 flex items-center justify-center">
          <Loader2 className="h-6 w-6 animate-spin text-primary" />
          <span className="ml-2 text-sm text-muted-foreground">
            Loading professions...
          </span>
        </CardContent>
      </Card>
    )
  }

  return (
    <Card>
      <CardHeader>
        <CardTitle>Career Transition Planner</CardTitle>
        <CardDescription>
          Select your current and target professions to discover your optimal learning path
        </CardDescription>
      </CardHeader>
      <CardContent className="space-y-6">
        {/* From Profession */}
        <div className="space-y-2">
          <label className="text-sm font-medium">Current Profession</label>
          <Select
            value={fromProfession}
            onChange={(e) => setFromProfession(e.target.value)}
            disabled={isLoading}
          >
            <option value="">Select current profession...</option>
            {professions.map((profession) => (
              <option key={profession.id} value={profession.id}>
                {profession.name} - {profession.industry}
              </option>
            ))}
          </Select>

          {selectedFrom && (
            <div className="mt-3 p-3 bg-muted rounded-md space-y-2">
              <p className="text-sm text-muted-foreground">
                {selectedFrom.description}
              </p>
              <div className="flex items-center gap-2 flex-wrap">
                <span className="text-xs font-medium">Required Skills:</span>
                <Badge variant="secondary">
                  {Object.keys(selectedFrom.required_skills).length} skills
                </Badge>
              </div>
            </div>
          )}
        </div>

        {/* Arrow Divider */}
        <div className="flex items-center justify-center">
          <ArrowRight className="h-6 w-6 text-muted-foreground" />
        </div>

        {/* To Profession */}
        <div className="space-y-2">
          <label className="text-sm font-medium">Target Profession</label>
          <Select
            value={toProfession}
            onChange={(e) => setToProfession(e.target.value)}
            disabled={isLoading}
          >
            <option value="">Select target profession...</option>
            {professions.map((profession) => (
              <option key={profession.id} value={profession.id}>
                {profession.name} - {profession.industry}
              </option>
            ))}
          </Select>

          {selectedTo && (
            <div className="mt-3 p-3 bg-muted rounded-md space-y-2">
              <p className="text-sm text-muted-foreground">
                {selectedTo.description}
              </p>
              <div className="flex items-center gap-2 flex-wrap">
                <span className="text-xs font-medium">Required Skills:</span>
                <Badge variant="secondary">
                  {Object.keys(selectedTo.required_skills).length} skills
                </Badge>
              </div>
            </div>
          )}
        </div>

        {/* Find Path Button */}
        <Button
          onClick={handleFindPath}
          disabled={!canFindPath || isLoading}
          className="w-full"
          size="lg"
        >
          {isLoading ? (
            <>
              <Loader2 className="mr-2 h-4 w-4 animate-spin" />
              Finding Path...
            </>
          ) : (
            <>
              <ArrowRight className="mr-2 h-4 w-4" />
              Find Learning Path
            </>
          )}
        </Button>

        {fromProfession === toProfession && fromProfession && (
          <p className="text-sm text-destructive text-center">
            Please select different professions
          </p>
        )}
      </CardContent>
    </Card>
  )
}
