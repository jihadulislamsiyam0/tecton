package cmd

import (
	"fmt"

	"github.com/BitterSecurity/Tecton/clients/launcher/internal/agentskill"
	"github.com/spf13/cobra"
)

var skillOptions agentskill.Options

var skillCmd = &cobra.Command{
	Use:   "skill",
	Short: "Install Tecton guidance for coding agents",
	Long: `Install the Tecton Agent Skill for coding agents such as
Claude Code or Codex, so they know how to drive a running Tecton
instance through the installed CLI (status, health, logs, interactive sessions).`,
}

var skillInstallCmd = &cobra.Command{
	Use:   "install",
	Short: "Install the Tecton Agent Skill for Claude Code or Codex",
	Long: `Install the Tecton Agent Skill for Claude Code, Codex, or both.

The skill teaches a coding agent how to connect to a running
Tecton instance: check status and health, read logs, and operate
interactive engagement sessions. MCP is an optional integration.`,
	Example: `  tecton skill install                  Install for Claude Code and Codex
  tecton skill install --client claude  Install for Claude Code only
  tecton skill install --client codex   Install for Codex only
  tecton skill install --force          Back up and replace a modified skill`,
	Args: cobra.NoArgs,
	RunE: func(cmd *cobra.Command, args []string) error {
		skillOptions.Version = version
		paths, err := agentskill.Install(cmd.Context(), skillOptions)
		for _, path := range paths {
			fmt.Fprintln(cmd.OutOrStdout(), "Installed Tecton Skill at", path)
		}
		return err
	},
}

func init() {
	skillInstallCmd.Flags().StringVar(&skillOptions.Client, "client", "both", "Coding agent: codex, claude, or both")
	skillInstallCmd.Flags().StringVar(&skillOptions.Source, "from", "", "Install from a local Tecton Skill directory")
	skillInstallCmd.Flags().BoolVar(&skillOptions.Force, "force", false, "Back up and replace a modified Tecton Skill")
	skillCmd.AddCommand(skillInstallCmd)
	rootCmd.AddCommand(skillCmd)
}
