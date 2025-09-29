QUERIES_VM = {
    "cpu": '''
        (irate(node_pressure_cpu_waiting_seconds_total{{job="{job}"}}[5m])) * 100
    ''',
    "memory": '''
        (irate(node_pressure_memory_waiting_seconds_total{{job="{job}"}}[5m])) * 100
        * on(instance) group_left(nodename) node_uname_info{{job="{job}"}}
    ''',
    "io": '''
        (irate(node_pressure_io_waiting_seconds_total{{job="{job}"}}[5m])) * 100
    ''',
    "irq": '''
        irate(node_pressure_irq_stalled_seconds_total{{job="{job}"}}[5m])
    ''',
    "uptime": '''
        node_time_seconds{{job="{job}"}} - node_boot_time_seconds{{job="{job}"}}
    ''',
}
