(function($){
    "use strict";
    $('[data-toggle="tooltip"]').tooltip();
    $('.menu-switch').on('click',function(event){
        $('.mainmenu').toggleClass('active');
        $(this).toggleClass('active');
        event.preventDefault()});
        new WOW().init();
        $.scrollUp({
            scrollText:'<i class="fa fa-long-arrow-up"></i>',
            easingType:'linear',
            scrollSpeed:900,
            animation:'fade'});
        $(function(){
            $(".main-menu ul li a, .mainmenu ul li a").bind('click',function(event){
                var $anchor=$(this);
                $('html, body').stop().animate({
                    scrollTop:$($anchor.attr('href')).offset().top
                },1000,'easeInOutExpo');
        event.preventDefault()
        })
    })
}(jQuery))

$(document).ready(function () {
    $('a[href*=#]').bind('click', function (e) {
            e.preventDefault(); // prevent hard jump, the default behavior

        var target = $(this).attr("href"); // Set the target as variable

        // perform animated scrolling by getting top-position of target-element and set it as scroll target
        $('html, body').stop().animate({
            scrollTop: $(target).offset().top
        }, 600, function () {
            location.hash = target; //attach the hash (#jumptarget) to the pageurl
        });

        return false;
    });
});

$(window).scroll(function () {
    var scrollDistance = $(window).scrollTop();

    // Show/hide menu on scroll
    //if (scrollDistance >= 850) {
    //      $('nav').fadeIn("fast");
    //} else {
    //      $('nav').fadeOut("fast");
    //}

    // Assign active class to nav links while scolling
    $('.page-section').each(function (i) {
        if ($(this).position().top <= scrollDistance) {
            $('.navigation a.active').removeClass('active');
            $('.navigation a').eq(i).addClass('active');
        }
    });
}).scroll();
        var selector = '.navigation__link';

$(selector).on('click', function(){
            $(selector).removeClass('active');
    $(this).addClass('active');
});


var buy = `<h3>Note on this Online Version</h3>
<p>Most, but not all of, of the published Packt title is
available at this website.  Some mentions of code setup or running
code cells will not apply to this static HTML, divided into short
sections.  There might be a few other words that are more about
the book context as well.</p>

<p>In other words, I encourage you to <b>buy the book itself!</b></p>

<img src="img/cover.png" width=50%"/>
`

function bookText(section) {
    if (section != "buy") {
        var content = document.getElementById(section).innerHTML;
    } else {
        content = buy;
    }
    book_text = document.getElementById('book-text')
    book_text.innerHTML = content;
    book_text.className = "shadow";
}

function screen_size_warning() {
    var screen_warning = `<h2>Device Limitation</h2><p>
Because of typographic and layout issues, navigation among the
sections of this chapter is not available on small devices or 
narrow browser windows.  Please read on a larger screen, using 
the table-of-contents available at right on those, or obtain <a href=
"https://www.amazon.com/Cleaning-Data-Effective-Science-command-line/dp/1801071292">
the printed or e-book editions</a> that escape this concern.</p>

<a href="https://www.amazon.com/Cleaning-Data-Effective-Science-command-line/dp/1801071292">
<img src="img/cover.png" width=50%"/></a>`

    screenres = document.body.clientWidth * window.devicePixelRatio;
    if (screenres < 1400) {
        book_text = document.getElementById('book-text')
        book_text.innerHTML = screen_warning;
        book_text.className = "shadow";
        main_nav = document.getElementById("mainNav"); 
        main_nav.outerHTML = "";
    }
}
screen_size_warning();

init_mathjax = function() {
    if (window.MathJax) {
    // MathJax loaded
        MathJax.Hub.Config({
            TeX: {
                equationNumbers: {
                autoNumber: "AMS",
                useLabelIds: true
                }
            },
            tex2jax: {
                inlineMath: [ ['$','$'], ["\\(","\\)"] ],
                displayMath: [ ['$$','$$'], ["\\[","\\]"] ],
                processEscapes: true,
                processEnvironments: true
            },
            displayAlign: 'center',
            CommonHTML: {
                linebreaks: { 
                automatic: true 
                }
            },
            "HTML-CSS": {
                linebreaks: { 
                automatic: true 
                }
            }
        });
    
        MathJax.Hub.Queue(["Typeset", MathJax.Hub]);
    }
}
init_mathjax();

