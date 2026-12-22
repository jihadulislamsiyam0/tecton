package cmd

import (
	"fmt"
	"os"
	"path/filepath"

	"github.com/BitterSecurity/Tecton/clients/launcher/internal/compose"
	"github.com/BitterSecurity/Tecton/clients/launcher/internal/config"
	"github.com/spf13/cobra"
)

var mcpCmd = &cobra.Command{
	Use:   "mcp",
	Short: "Connect coding agents to a running Tecton instance",
	Long: `Expose Tecton's MCP tools to coding agents over the Model
Context Protocol (MCP).

Start Tecton first ('tecton start'), then point your coding
agent at this MCP server so it can drive a running Tecton
instance: check status and health, read logs, and follow engagement
workflows.`,
	Example: `  tecton mcp serve             Serve Tecton MCP tools over stdio

  # Register with Claude Code (run after 'tecton start'):
  claude mcp add tecton -- tecton mcp serve`,
}

var mcpServeCmd = &cobra.Command{
	Use:   "serve",
	Short: "Serve Tecton MCP tools over stdio",
	Long:  "Serve Tecton MCP tools over stdio for Claude Code, Codex, or another MCP client. Start Tecton first.",
	Args:  cobra.NoArgs,
	RunE: func(cmd *cobra.Command, args []string) error {
		home := config.TectonHome()
		for _, name := range []string{"docker-compose.yml", ".env"} {
			if _, err := os.Stat(filepath.Join(home, name)); err != nil {
				return fmt.Errorf("Tecton is not installed at %s; run tecton onboard first: %w", home, err)
			}
		}
		return compose.New().RunMCPStdio()
	},
}

func init() {
	mcpCmd.AddCommand(mcpServeCmd)
	rootCmd.AddCommand(mcpCmd)
}
