package cmd

import (
	"strings"
	"testing"
)

func TestValidateDesktopSandboxMounts(t *testing.T) {
	good := []byte(`[{"Source":"/home/user/.tecton/workspace/first","Destination":"/workspace"}]`)
	if err := validateDesktopSandboxMounts(good, "/home/user/.tecton/workspace/first"); err != nil {
		t.Fatal(err)
	}
	for _, test := range []struct{ mounts, reason string }{
		{`[{"Source":"/home/user/.tecton/workspace/second","Destination":"/workspace"}]`, "workspace_mount_mismatch"},
		{`[{"Source":"/home/user/.tecton/workspace/first","Destination":"/other"}]`, "workspace_mount_missing"},
		{`not-json`, "read existing sandbox mounts"},
	} {
		err := validateDesktopSandboxMounts([]byte(test.mounts), "/home/user/.tecton/workspace/first")
		if err == nil || !strings.HasPrefix(err.Error(), test.reason+":") {
			t.Fatalf("expected %s for %s, got %v", test.reason, test.mounts, err)
		}
	}
}
