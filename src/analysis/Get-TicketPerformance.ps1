function Get-TicketPerformance {

    param(
        [Parameter(Mandatory)]
        [string]$Dimension
    )

    $tickets |
    Group-Object -Property $Dimension |
    ForEach-Object {

        $total = $_.Count

        $dissatisfied = (
            $_.Group | Where-Object {
                [int]$_.Satisfaction_Score -le 2
            } | Measure-Object
        ).Count

        $resolution = (
            $_.Group |
            Measure-Object Resolution_Time_Hours -Average
        ).Average

        $satisfaction = (
            $_.Group |
            Measure-Object Satisfaction_Score -Average
        ).Average

        [PSCustomObject]@{
            Segment = $_.Name
            Tickets = $total
            Dissatisfied = $dissatisfied
            DissatisfactionPct = [math]::Round(
                ($dissatisfied / $total) * 100, 2
            )
            AvgResolutionHrs = [math]::Round(
                $resolution, 2
            )
            AvgSatisfaction = [math]::Round(
                $satisfaction, 2
            )
        }
    } |
    Sort-Object DissatisfactionPct -Descending

}
