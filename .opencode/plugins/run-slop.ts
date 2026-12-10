import { spawn } from "node:child_process"
import { Plugin } from "@opencode/plugin"

export default Plugin.define({
  id: "run_slop",
  async setup(ctx) {
    await ctx.tool.transform((editor) => {
      editor.add({
        name: "run_slop",
        description: "Run a SlopLang file with the Sloperator and return its stdout, stderr, and exit code.",
        input: {
          type: "object",
          properties: {
            path: {
              type: "string",
              description: "Path to a .slop file, relative to the project root or absolute.",
            },
          },
          required: ["path"],
          additionalProperties: false,
        },
        options: { codemode: false },
        execute: async ({ path }, { signal }) => {
          const result = await new Promise<{
            stdout: string
            stderr: string
            exitCode: number
          }>((resolve, reject) => {
            const child = spawn(
              "uv",
              ["run", "--no-active", "sloperator.py", path],
              {
                cwd: ctx.location.project.directory,
                signal,
              },
            )
            let stdout = ""
            let stderr = ""

            child.stdout.setEncoding("utf8")
            child.stderr.setEncoding("utf8")
            child.stdout.on("data", (chunk: string) => {
              stdout += chunk
            })
            child.stderr.on("data", (chunk: string) => {
              stderr += chunk
            })
            child.on("error", reject)
            child.on("close", (code) => {
              resolve({ stdout, stderr, exitCode: code ?? 1 })
            })
          })

          return { content: JSON.stringify(result) }
        },
      })
    })
  },
})
