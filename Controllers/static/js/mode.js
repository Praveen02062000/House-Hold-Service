
function CheckMode() {
    const ls = localStorage
    if (ls.getItem("HHM") === null) {
        ls.setItem("HHM", "light");
        return "light";
    }
    return ls.getItem("HHM");

}


$().ready(() => {


    function ResCheckMode() {
        const resmode = CheckMode()

        if (resmode === "light") {
            $(".darkmode-icon").css("color:#013f39;");
            // $(".light-icon").hide();

            $("#main-dash").attr("class", "main-dash-light")
            $("#dash-con").attr("class", "dash-con-light")
            $("#icon-a").attr("class", 'dash-con-light')

        } else {
            // $(".light-icon").show();
            $(".darkmode-icon").css("color:white;");
            $("#main-dash").attr("class", "main-dash-dark")
            $("#dash-con").attr("class", "dash-con-dark")
            $("#icon-a").attr("class", "dash-con-dark")
        }
    }
    $(".add-cat-main-con").hide()
    ResCheckMode()
    $(".darkmode-icon").click(() => {
        const ls = localStorage;
        if (ls.getItem("HHM") === "light") {
            $(".darkmode-icon").css("color:white;");
            $("#main-dash").attr("class", "main-dash-dark")
            $("#dash-con").attr("class", "dash-con-dark")
            $("#icon-a").attr("class", 'dash-con-dark')
            ls.setItem("HHM", "dark");
        } else {
            $(".darkmode-icon").css("color:#013f39;");
            $("#main-dash").attr("class", "main-dash-light")
            $("#dash-con").attr("class", "dash-con-light")
            $("#icon-a").attr("class", 'dash-con-light')
            ls.setItem("HHM", "light");
        }


    })

    $(".add-cat-con").click(() => {
        $(".add-cat-main-con").toggle()
    })

    let childcount = $('.ver-item-con').length;
    console.log(childcount)
    for (let i = 0; i < childcount; i++) {
        $(`#rdc${i}`).hide()
    }
    for (let i = 0; i < childcount; i++) {
        $(`.expand-btn${i}`).click(() => {
            $(`#rdc${i}`).toggle()
            for (let j = 0; j < childcount; j++) {
                if (i !== j) {
                    $(`#rdc${j}`).hide()
                }
            }
        })

    }





})


console.log("welcome")