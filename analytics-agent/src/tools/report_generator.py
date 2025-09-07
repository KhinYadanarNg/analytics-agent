class ReportGenerator:
    def __init__(self, data):
        self.data = data

    def generate_report(self):
        # Logic to generate report based on the provided data
        report = {
            "summary": self.summarize_data(),
            "details": self.get_detailed_analysis(),
        }
        return report

    def summarize_data(self):
        # Logic to summarize the data
        return {"total_entries": len(self.data)}

    def get_detailed_analysis(self):
        # Logic to perform detailed analysis on the data
        return [{"entry": entry} for entry in self.data]