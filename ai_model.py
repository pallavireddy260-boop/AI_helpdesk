
def get_solution(problem):

    problem = problem.lower()

    if "wifi" in problem or "internet" in problem:
        return (
            "Wi-Fi Troubleshooting:\n"
            "1. Check whether Wi-Fi is switched on.\n"
            "2. Restart your router.\n"
            "3. Forget the network and reconnect.\n"
            "4. Check your internet connection."
        )

    elif "password" in problem:
        return (
            "Password Assistance:\n"
            "1. Open the login page.\n"
            "2. Select Forgot Password.\n"
            "3. Verify your registered email.\n"
            "4. Create a new strong password."
        )

    elif "printer" in problem:
        return (
            "Printer Troubleshooting:\n"
            "1. Check the printer power supply.\n"
            "2. Check USB or Wi-Fi connection.\n"
            "3. Check printer paper and ink.\n"
            "4. Restart the printer."
        )

    elif "slow" in problem:
        return (
            "System Performance Assistance:\n"
            "1. Close unnecessary applications.\n"
            "2. Restart your computer.\n"
            "3. Remove unwanted temporary files.\n"
            "4. Check available storage."
        )

    else:
        return (
            "We received your IT issue.\n"
            "1. Restart your device.\n"
            "2. Check your network connection.\n"
            "3. Check for software updates.\n"
            "4. Contact your IT administrator "
            "if the issue continues."
        )
