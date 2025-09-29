NODE_QUERIES = {
    "memory": '''100 * (1 - (node_memory_MemAvailable_bytes{job="node-exporter"} / node_memory_MemTotal_bytes{job="node-exporter"})) * on(instance) group_left(nodename) node_uname_info{job="node-exporter"}''',
    "cpu": '''(100 - avg by (instance) (rate(node_cpu_seconds_total{mode="idle",job="node-exporter"}[5m])) * 100) * on(instance) group_left(nodename) node_uname_info{job="node-exporter"}''',
    "disk": '''((node_filesystem_size_bytes{job="node-exporter", mountpoint="/", fstype!="rootfs"} 
        - node_filesystem_avail_bytes{job="node-exporter", mountpoint="/", fstype!="rootfs"})
        / node_filesystem_size_bytes{job="node-exporter", mountpoint="/", fstype!="rootfs"}) * 100 * on(instance) group_left(nodename) node_uname_info{job="node-exporter"}''',
    "uptime": '''node_time_seconds{job="node-exporter"} - node_boot_time_seconds{job="node-exporter"}'''
}
