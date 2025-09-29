RED_QUERIES = {
    "cpu_max": '''
        max by (label_application_group, label_app_kubernetes_io_name) (
            rate(container_cpu_usage_seconds_total{{metrics_path="/metrics/cadvisor", container!=""}}[1m])
            * on(pod) group_left(label_application_group, label_app_kubernetes_io_name) (
                kube_pod_labels{{label_app_kubernetes_io_name="{service_name}", label_application_group="{application_group}"}}
            )
        )
    ''',
    "cpu_avg": '''
        avg by (label_application_group, label_app_kubernetes_io_name) (
            rate(container_cpu_usage_seconds_total{{metrics_path="/metrics/cadvisor", container!=""}}[1m])
            * on(pod) group_left(label_application_group, label_app_kubernetes_io_name) (
                kube_pod_labels{{label_app_kubernetes_io_name="{service_name}", label_application_group="{application_group}"}}
            )
        )
    ''',
    "req_rate": '''
        sum(
            rate(traces_span_metrics_duration_milliseconds_count{{service_name="{service_name}", span_kind="SPAN_KIND_SERVER", http_route=~"/"}}[1m])
        ) by (span_name)
    ''',
    "cpu_throttling": '''
        sum(
            increase(container_cpu_cfs_throttled_periods_total{{job="kubelet1", container="{service_name}", metrics_path="/metrics/cadvisor"}}[5m])
        ) by (container)
        /
        sum(
            increase(container_cpu_cfs_periods_total{{job="kubelet1", container="{service_name}", metrics_path="/metrics/cadvisor"}}[5m])
        ) by (container)
    ''',
    "p99": '''
        histogram_quantile(
            0.99,
            sum by (le, service_name) (
                rate(traces_span_metrics_duration_milliseconds_bucket{{span_kind="SPAN_KIND_SERVER", service_name="{service_name}"}}[1m])
            )
        )
    ''',
    "p95": '''
        histogram_quantile(
            0.95,
            sum by (le, service_name) (
                rate(traces_span_metrics_duration_milliseconds_bucket{{span_kind="SPAN_KIND_SERVER", service_name="{service_name}"}}[1m])
            )
        )
    ''',
    "p90": '''
        histogram_quantile(
            0.90,
            sum by (le, service_name) (
                rate(traces_span_metrics_duration_milliseconds_bucket{{span_kind="SPAN_KIND_SERVER", service_name="{service_name}"}}[1m])
            )
        )
    ''',
    "success_rate": '''
        (
            sum(
                rate(
                    traces_span_metrics_duration_milliseconds_count{{
                        service_name="{service_name}",
                        span_kind="SPAN_KIND_SERVER",
                        http_status_code=~"^2.*|^3.*",
                    }}[5m]
                ) or on() vector(0)
            )
            +
            sum(
                rate(
                    traces_span_metrics_duration_milliseconds_count{{
                        service_name="{service_name}",
                        span_kind="SPAN_KIND_SERVER",
                        rpc_grpc_status_code=~"0|1",
                    }}[5m]
                ) or on() vector(0)
            )
        )
        * 100
        /
        sum(
            rate(
                traces_span_metrics_duration_milliseconds_count{{
                    span_kind="SPAN_KIND_SERVER",
                    service_name="{service_name}",
                }}[5m]
            )
        )
    ''',
    "error_rate": '''
        (
            sum(
                rate(
                    traces_span_metrics_duration_milliseconds_count{{
                        service_name="{service_name}",
                        span_kind="SPAN_KIND_SERVER",
                        http_status_code!~"^2.*|^3.*",
                        rpc_grpc_status_code="",
                        http_status_code!=""
                    }}[5m]
                ) or on() vector(0)
            )
            +
            sum(
                rate(
                    traces_span_metrics_duration_milliseconds_count{{
                        service_name="{service_name}",
                        span_kind="SPAN_KIND_SERVER",
                        rpc_grpc_status_code!~"^0$",
                        http_status_code="",
                        rpc_grpc_status_code!=""
                    }}[5m]
                ) or on() vector(0)
            )
        )
        * 100
        /
        sum(
            rate(
                traces_span_metrics_duration_milliseconds_count{{
                    span_kind="SPAN_KIND_SERVER",
                    service_name="{service_name}",
                }}[5m]
            )
        )
    ''',
    "top_routes": '''
        topk(
            10,
            sum(
                traces_span_metrics_duration_milliseconds_count{{
                    service_name="{service_name}"
                }}
            ) by (http_route)
        )
    ''',
    "slow_route": '''
        topk(
            10,
            (
                sum(
                    traces_span_metrics_duration_milliseconds_sum{{
                        service_name="{service_name}"
                    }}
                ) by (http_route)
                /
                sum(
                    traces_span_metrics_duration_milliseconds_count{{
                        service_name="{service_name}"
                    }}
                ) by (http_route)
            )
        )
    '''
}