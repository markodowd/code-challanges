pub fn status_line(agent: &str, task: &str, percent: u32) -> String {
    format!(
        "[{}] {}: {}%",
        agent.trim().to_uppercase(),
        task.trim(),
        percent.min(100)
    )
}
