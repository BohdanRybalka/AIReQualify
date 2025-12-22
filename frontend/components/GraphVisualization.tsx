"use client"

import { useEffect, useState, useCallback, useMemo } from "react"
import ReactFlow, {
  Background,
  Controls,
  MiniMap,
  Node,
  Edge,
  useNodesState,
  useEdgesState,
  MarkerType,
} from "reactflow"
import "reactflow/dist/style.css"
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card"
import { Badge } from "@/components/ui/badge"
import { Loader2 } from "lucide-react"
import api from "@/lib/api"
import { getCategoryColor } from "@/lib/utils"
import type { KnowledgeGraph, LearningPath, FlowNode, FlowEdge } from "@/lib/types"

interface GraphVisualizationProps {
  learningPath?: LearningPath | null
  highlightPath?: boolean
}

export default function GraphVisualization({
  learningPath,
  highlightPath = true,
}: GraphVisualizationProps) {
  const [loading, setLoading] = useState(true)
  const [nodes, setNodes, onNodesChange] = useNodesState([])
  const [edges, setEdges, onEdgesChange] = useEdgesState([])
  const [graphStats, setGraphStats] = useState<KnowledgeGraph['stats'] | null>(null)

  // Convert backend graph to React Flow format
  const buildFlowGraph = useCallback(
    (graph: KnowledgeGraph, path?: LearningPath) => {
      // Create a Set of skill IDs in the path for quick lookup
      const pathSkillIds = new Set(path?.skill_sequence || [])
      const pathEdges = new Set<string>()

      // Build path edges Set
      if (path && path.skill_sequence.length > 1) {
        for (let i = 0; i < path.skill_sequence.length - 1; i++) {
          const edgeId = `${path.skill_sequence[i]}-${path.skill_sequence[i + 1]}`
          pathEdges.add(edgeId)
        }
      }

      // Layout: Force-directed simulation (simple grid for MVP)
      const columns = Math.ceil(Math.sqrt(graph.nodes.length))
      const cellWidth = 200
      const cellHeight = 150

      const flowNodes: Node[] = graph.nodes.map((node, index) => {
        const isInPath = pathSkillIds.has(node.id)
        const isStart = path && path.skill_sequence[0] === node.id
        const isGoal =
          path && path.skill_sequence[path.skill_sequence.length - 1] === node.id

        const row = Math.floor(index / columns)
        const col = index % columns

        return {
          id: node.id,
          type: "default",
          position: {
            x: col * cellWidth + Math.random() * 50, // Add slight randomness
            y: row * cellHeight + Math.random() * 50,
          },
          data: {
            label: node.label,
            category: node.category,
            complexity: node.complexity,
            isInPath,
            isStart,
            isGoal,
          },
          style: {
            background: isInPath
              ? isStart
                ? "#10b981" // green for start
                : isGoal
                ? "#f59e0b" // amber for goal
                : "#3b82f6" // blue for path
              : "#ffffff", // white background for non-path nodes
            color: isInPath ? "#fff" : "#1e293b", // white for path, dark for others
            border: isInPath
              ? "3px solid #1e40af"
              : `2px solid ${getCategoryColor(node.category).replace("bg-", "#")}`,
            borderRadius: "8px",
            padding: "10px",
            fontSize: "12px",
            fontWeight: isInPath ? "600" : "500",
            width: 150,
            boxShadow: isInPath
              ? "0 10px 15px -3px rgba(0, 0, 0, 0.3)"
              : "0 4px 6px -1px rgba(0, 0, 0, 0.1)",
            textShadow: isInPath ? "0 1px 2px rgba(0, 0, 0, 0.3)" : "none",
          },
        }
      })

      const flowEdges: Edge[] = graph.edges.map((edge) => {
        const edgeId = `${edge.source}-${edge.target}`
        const isInPath = pathEdges.has(edgeId)

        return {
          id: edgeId,
          source: edge.source,
          target: edge.target,
          animated: isInPath && highlightPath,
          style: {
            stroke: isInPath ? "#3b82f6" : "#cbd5e1",
            strokeWidth: isInPath ? 3 : 1,
          },
          markerEnd: {
            type: MarkerType.ArrowClosed,
            color: isInPath ? "#3b82f6" : "#cbd5e1",
          },
          data: {
            weight: edge.weight,
            similarity: edge.similarity,
            isInPath,
          },
        }
      })

      setNodes(flowNodes)
      setEdges(flowEdges)
      setGraphStats(graph.stats)
    },
    [setNodes, setEdges, highlightPath]
  )

  // Load knowledge graph on mount
  useEffect(() => {
    async function loadGraph() {
      try {
        setLoading(true)
        const graph = await api.getKnowledgeGraph()
        buildFlowGraph(graph, learningPath || undefined)
      } catch (error) {
        console.error("Failed to load knowledge graph:", error)
      } finally {
        setLoading(false)
      }
    }

    loadGraph()
  }, []) // Only on mount

  // Update graph when learningPath changes
  useEffect(() => {
    if (!loading && learningPath) {
      api.getKnowledgeGraph().then((graph) => {
        buildFlowGraph(graph, learningPath)
      })
    }
  }, [learningPath, buildFlowGraph, loading])

  // Custom node component with tooltip
  const nodeTypes = useMemo(
    () => ({
      // Can add custom node types here if needed
    }),
    []
  )

  if (loading) {
    return (
      <Card className="h-[600px]">
        <CardContent className="h-full flex items-center justify-center">
          <div className="text-center space-y-4">
            <Loader2 className="h-10 w-10 animate-spin text-primary mx-auto" />
            <div>
              <p className="text-lg font-medium">Building Knowledge Graph</p>
              <p className="text-sm text-muted-foreground">
                This may take a few moments...
              </p>
            </div>
          </div>
        </CardContent>
      </Card>
    )
  }

  return (
    <Card className="h-[600px]">
      <CardHeader>
        <div className="flex items-center justify-between">
          <CardTitle>Skills Knowledge Graph</CardTitle>
          {graphStats && (
            <div className="flex gap-2">
              <Badge variant="secondary">
                {graphStats.num_nodes} Skills
              </Badge>
              <Badge variant="secondary">
                {graphStats.num_edges} Connections
              </Badge>
            </div>
          )}
        </div>
      </CardHeader>
      <CardContent className="h-[calc(100%-80px)] p-0">
        <ReactFlow
          nodes={nodes}
          edges={edges}
          onNodesChange={onNodesChange}
          onEdgesChange={onEdgesChange}
          nodeTypes={nodeTypes}
          fitView
          attributionPosition="bottom-left"
          minZoom={0.1}
          maxZoom={2}
        >
          <Background />
          <Controls />
          <MiniMap
            nodeColor={(node) => {
              if (node.data.isStart) return "#10b981"
              if (node.data.isGoal) return "#f59e0b"
              if (node.data.isInPath) return "#3b82f6"
              return "#94a3b8"
            }}
            maskColor="rgba(0, 0, 0, 0.1)"
          />
        </ReactFlow>
      </CardContent>
    </Card>
  )
}
