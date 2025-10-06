import json
from datetime import datetime

# Read the JSON report
print("Reading Semgrep JSON report...")
with open('semgrep-report.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

# Extract basic information safely
total_findings = len(data.get('results', []))
version = data.get('version', 'Unknown')
files_scanned = len(data.get('paths', {}).get('scanned', []))

# Start building HTML
html_content = []
html_content.append('<!DOCTYPE html>')
html_content.append('<html lang="en">')
html_content.append('<head>')
html_content.append('<meta charset="UTF-8">')
html_content.append('<title>Semgrep Security Report</title>')
html_content.append('</head>')
html_content.append('<body>')

# Header
html_content.append('<h1>Semgrep Security Scan Report</h1>')
html_content.append(f'<p><strong>Generated:</strong> {datetime.now().strftime("%B %d, %Y at %I:%M %p")}</p>')
html_content.append(f'<p><strong>Semgrep Version:</strong> {version}</p>')

# Summary Section
html_content.append('<h2>Summary</h2>')
html_content.append('<ul>')
html_content.append(f'<li><strong>Total Findings:</strong> {total_findings}</li>')
html_content.append(f'<li><strong>Files Scanned:</strong> {files_scanned}</li>')

# Count severities if available
if total_findings > 0:
    severity_counts = {}
    for result in data.get('results', []):
        severity = result.get('extra', {}).get('severity', 'UNKNOWN')
        severity_counts[severity] = severity_counts.get(severity, 0) + 1

    for severity, count in severity_counts.items():
        html_content.append(f'<li><strong>{severity}:</strong> {count}</li>')

html_content.append('</ul>')

# Detailed Findings
html_content.append('<h2>Detailed Findings</h2>')

if total_findings == 0:
    html_content.append('<p><strong>No security issues found!</strong></p>')
else:
    for idx, result in enumerate(data.get('results', []), 1):
        html_content.append('<hr>')
        html_content.append(f'<h3>Finding #{idx}</h3>')

        # Basic Information
        html_content.append('<h4>Basic Information</h4>')
        html_content.append('<ul>')

        # Check ID
        if 'check_id' in result:
            html_content.append(f'<li><strong>Rule ID:</strong> {result["check_id"]}</li>')

        # File path
        if 'path' in result:
            html_content.append(f'<li><strong>File:</strong> {result["path"]}</li>')

        # Line numbers
        if 'start' in result and 'end' in result:
            start_line = result['start'].get('line', 'N/A')
            end_line = result['end'].get('line', 'N/A')
            html_content.append(f'<li><strong>Lines:</strong> {start_line} to {end_line}</li>')

        # Severity
        if 'extra' in result and 'severity' in result['extra']:
            html_content.append(f'<li><strong>Severity:</strong> {result["extra"]["severity"]}</li>')

        html_content.append('</ul>')

        # Message
        if 'extra' in result and 'message' in result['extra']:
            html_content.append('<h4>Description</h4>')
            html_content.append(f'<p>{result["extra"]["message"]}</p>')

        # Metadata section
        if 'extra' in result and 'metadata' in result['extra']:
            metadata = result['extra']['metadata']
            html_content.append('<h4>Additional Details</h4>')
            html_content.append('<ul>')

            # Category
            if 'category' in metadata:
                html_content.append(f'<li><strong>Category:</strong> {metadata["category"]}</li>')

            # Likelihood
            if 'likelihood' in metadata:
                html_content.append(f'<li><strong>Likelihood:</strong> {metadata["likelihood"]}</li>')

            # Impact
            if 'impact' in metadata:
                html_content.append(f'<li><strong>Impact:</strong> {metadata["impact"]}</li>')

            # Confidence
            if 'confidence' in metadata:
                html_content.append(f'<li><strong>Confidence:</strong> {metadata["confidence"]}</li>')

            # Vulnerability Class
            if 'vulnerability_class' in metadata:
                vuln_classes = metadata['vulnerability_class']
                if isinstance(vuln_classes, list):
                    html_content.append(f'<li><strong>Vulnerability Type:</strong> {", ".join(vuln_classes)}</li>')
                else:
                    html_content.append(f'<li><strong>Vulnerability Type:</strong> {vuln_classes}</li>')

            html_content.append('</ul>')

            # CWE Information
            if 'cwe' in metadata:
                cwe_list = metadata['cwe']
                if isinstance(cwe_list, list) and len(cwe_list) > 0:
                    html_content.append('<h4>CWE (Common Weakness Enumeration)</h4>')
                    html_content.append('<ul>')
                    for cwe in cwe_list:
                        html_content.append(f'<li>{cwe}</li>')
                    html_content.append('</ul>')

            # OWASP Information
            if 'owasp' in metadata:
                owasp_list = metadata['owasp']
                if isinstance(owasp_list, list) and len(owasp_list) > 0:
                    html_content.append('<h4>OWASP Categories</h4>')
                    html_content.append('<ul>')
                    for owasp in owasp_list:
                        html_content.append(f'<li>{owasp}</li>')
                    html_content.append('</ul>')

            # References and Fix Guidance
            if 'references' in metadata:
                references = metadata['references']
                if isinstance(references, list) and len(references) > 0:
                    html_content.append('<h4>References and Fix Guidance</h4>')
                    html_content.append('<ul>')
                    for ref in references:
                        html_content.append(f'<li><a href="{ref}" target="_blank">{ref}</a></li>')
                    html_content.append('</ul>')

            # Source URL
            if 'source' in metadata:
                html_content.append('<h4>Rule Source</h4>')
                html_content.append(f'<p><a href="{metadata["source"]}" target="_blank">{metadata["source"]}</a></p>')

# Scan Statistics
if 'time' in data and 'profiling_times' in data['time']:
    html_content.append('<hr>')
    html_content.append('<h2>Scan Statistics</h2>')
    html_content.append('<ul>')

    profiling = data['time']['profiling_times']
    if 'total_time' in profiling:
        html_content.append(f'<li><strong>Total Scan Time:</strong> {round(profiling["total_time"], 2)} seconds</li>')
    if 'core_time' in profiling:
        html_content.append(f'<li><strong>Core Analysis Time:</strong> {round(profiling["core_time"], 2)} seconds</li>')

    html_content.append('</ul>')

# Files Scanned List
if 'paths' in data and 'scanned' in data['paths']:
    scanned_files = data['paths']['scanned']
    if len(scanned_files) > 0:
        html_content.append('<h2>Files Scanned</h2>')
        html_content.append('<ul>')
        for file in scanned_files:
            html_content.append(f'<li>{file}</li>')
        html_content.append('</ul>')

# Footer
# html_content.append('<hr>')
# html_content.append('<p><em>This report was automatically generated from Semgrep scan results.</em></p>')
# html_content.append('</body>')
# html_content.append('</html>')

# Join all HTML parts and save
final_html = '\n'.join(html_content)

output_file = 'semgrep_report.html'
with open(output_file, 'w', encoding='utf-8') as f:
    f.write(final_html)

print(f"\nSuccess! HTML report generated: {output_file}")
print(f"📊 Found {total_findings} security issue(s)")
print(f"📁 Scanned {files_scanned} files")
print(f"\n👉 Open '{output_file}' in your browser to view the report!")