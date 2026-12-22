package cmd

func applyResumeEnv(env map[string]string, thread string, latest bool) {
	switch {
	case latest:
		env["TECTON_RESUME_LATEST"] = "true"
	case thread == "picker":
		env["TECTON_RESUME_PICKER"] = "true"
	case thread != "":
		env["TECTON_THREAD_ID"] = thread
	}
}
