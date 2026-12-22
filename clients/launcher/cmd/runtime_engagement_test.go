package cmd

import (
	"os"
	"strings"
	"testing"
)

// Every surface the launcher starts declares the engagement bound to /workspace
// through the same call. The Desktop serve invocation used to declare nothing,
// which made the runtime treat its per-engagement mount as a shared root.
func TestBindRuntimeEngagementDeclaresTheNameForEverySurface(t *testing.T) {
	const engagement = "acme-web"

	surfaces := []struct {
		name    string
		serve   bool
		desktop map[string]string
	}{
		{name: "start (CLI/TUI)", serve: false},
		{name: "attach", serve: true},
		{name: "serve for a host client", serve: true},
		{name: "serve for Desktop with a model runtime", serve: true, desktop: map[string]string{
			"TECTON_DESKTOP_PROVIDER": "openai",
			"TECTON_DESKTOP_MODEL":    "openai/gpt-5",
			"TECTON_DESKTOP_API_KEY":  strings.Repeat("k", 24),
		}},
	}
	for _, surface := range surfaces {
		t.Run(surface.name, func(t *testing.T) {
			for _, key := range []string{
				"TECTON_DESKTOP_PROVIDER", "TECTON_DESKTOP_MODEL",
				"TECTON_DESKTOP_API_KEY", "TECTON_DESKTOP_AUTH_FILE",
			} {
				t.Setenv(key, surface.desktop[key])
			}
			t.Setenv(runtimeEngagementEnv, "stale-from-previous-run")

			runtime, err := parseDesktopRuntime(surface.serve)
			if err != nil {
				t.Fatal(err)
			}
			if (surface.desktop != nil) != (runtime != nil) {
				t.Fatalf("surface %q did not model a Desktop model runtime as intended", surface.name)
			}

			if err := bindRuntimeEngagement(engagement); err != nil {
				t.Fatal(err)
			}
			if got := os.Getenv(runtimeEngagementEnv); got != engagement {
				t.Fatalf("%s declared %q, want %q", surface.name, got, engagement)
			}
		})
	}
}
