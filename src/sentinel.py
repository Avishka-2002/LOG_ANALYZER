import click
import pandas as pd
import re
import os

def parse_nginx_errors(log_path):
    pattern = r'(?P<ip>\d+\.\d+\.\d+\.\d+).*?"(?P<method>\w+)\s+(?P<path>.*?)\s+HTTP.*?"\s+(?P<status>\d{3})'
    error_entries = []

    with open(log_path, 'r') as f:
        for line in f:
            match = re.search(pattern, line)
            if match:
                data = match.groupdict()
                if data['status'].startswith(('4', '5')):
                    error_entries.append(data)

    return pd.DataFrame(error_entries)

def read_system_errors(excel_path):
    return pd.read_excel(excel_path)

def merge_and_export(nginx_df, system_df, output_path):
    nginx_df['Source'] = 'NGINX'
    system_df['Source'] = 'System'
    combined = pd.concat([nginx_df, system_df], ignore_index=True)
    combined.to_csv(output_path, index=False)

@click.command()
@click.option('--logfile', default='logs/access.log', help='NGINX log file path')
@click.option('--sysfile', default='system/system_errors.xlsx', help='System error Excel file')
@click.option('--output', default='output/final_report.csv', help='CSV output path')
def cli(logfile, sysfile, output):
    if not os.path.exists(logfile):
        click.echo('❌ NGINX log file not found.')
        return
    if not os.path.exists(sysfile):
        click.echo('❌ System error Excel file not found.')
        return

    nginx_df = parse_nginx_errors(logfile)
    system_df = read_system_errors(sysfile)
    merge_and_export(nginx_df, system_df, output)
    click.echo(f'✅ Final report saved to {output}')

if __name__ == '__main__':
    cli()