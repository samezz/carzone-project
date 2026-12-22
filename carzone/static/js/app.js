$(function () {

    'use strict';

    // Showing page loader
    $(window).on('load', function () {
        populateColorPlates();
        setTimeout(function () {
            $(".page_loader").fadeOut("fast");
        }, 100);

        if ($('body .filter-portfolio').length > 0) {
            $(function () {
                $('.filter-portfolio').filterizr(
                    {
                        delay: 0
                    }
                );
            });
            $('.filteriz-navigation li').on('click', function () {
                $('.filteriz-navigation .filtr').removeClass('active');
                $(this).addClass('active');
            });
        }
    });


    // Made the left sidebar's min-height to window's height
    var winHeight = $(window).height();
    $('.dashboard-nav').css('min-height', winHeight);


    // Magnify activation
    $('.portfolio-item').magnificPopup({
        delegate: 'a',
        type: 'image',
        gallery:{enabled:true}
    });

    // Magnify activation for car gallery
    $('.car-magnify-gallery').each(function () {
        $(this).magnificPopup({
            delegate: 'a',
            type: 'image',
            gallery: { enabled: true },
            closeOnContentClick: false,
            closeBtnInside: true,
            mainClass: 'mfp-fade',
        });
    });

    // Prevent click on car gallery from closing the popup
    $(document).on('click', '.car-magnify-gallery a', function (e) {
        e.stopPropagation();
    });

    // Car thumbnail activation
    $('.car-thumbnail').each(function () {
        var $thumb = $(this);
        if ($thumb.closest('.car-details-page').length) {
            return;
        }
        var $mainImg = $thumb.find('.car-img img').first();
        if (!$mainImg.length) {
            return;
        }
        var urls = $thumb.find('.car-magnify-gallery a[href]').map(function () {
            return $(this).attr('href');
        }).get();
        if (urls.length < 2) {
            return;
        }
        var originalSrc = $mainImg.attr('src');
        $thumb.on('mousemove.carGalleryPreview', function (e) {
            var width = $thumb.innerWidth();
            if (!width) {
                return;
            }
            var offsetLeft = $thumb.offset().left;
            var idx = Math.floor(((e.pageX - offsetLeft) / width) * urls.length);
            if (idx < 0) {
                idx = 0;
            }
            if (idx >= urls.length) {
                idx = urls.length - 1;
            }
            if ($mainImg.attr('src') !== urls[idx]) {
                $mainImg.attr('src', urls[idx]);
            }
        }).on('mouseleave.carGalleryPreview', function () {
            $mainImg.attr('src', originalSrc);
        });
    });

    // Car details slider activation
    var $carDetailsSlider = $('#carDetailsSlider');
    if ($carDetailsSlider.length) {
        $carDetailsSlider.carousel({ interval: false });

        var syncCarDetailThumbs = function (index) {
            var $section = $carDetailsSlider.find('.carousel-indicators');
            $section.find('li').removeClass('active');
            $section.find('a').removeClass('selected');
            var $active = $section.find('[data-slide-to="' + index + '"]');
            $active.addClass('selected');
            $active.closest('li').addClass('active');
        };

        // Go to car detail slide
        var goToCarDetailSlide = function (index) {
            if (isNaN(index) || index < 0) {
                return;
            }
            $carDetailsSlider.carousel(index);
            syncCarDetailThumbs(index);
        };

        // Sync car detail thumbs
        $carDetailsSlider.on('slid.bs.carousel', function (e) {
            syncCarDetailThumbs($(e.relatedTarget).index());
        });

        // Go to car detail slide on click
        $carDetailsSlider.on('click', '[data-slide-to]', function (e) {
            e.preventDefault();
            goToCarDetailSlide(parseInt($(this).attr('data-slide-to'), 10));
        });

        // Go to car detail slide on mouse enter
        $carDetailsSlider.on('mouseenter', '[data-slide-to]', function () {
            goToCarDetailSlide(parseInt($(this).attr('data-slide-to'), 10));
        });

        // Open car details gallery on click
        $(document).on('click', '.car-details-expand-trigger', function (e) {
            e.preventDefault();
            e.stopPropagation();
            var $gallery = $(this).closest('.car-details-gallery');
            var $links = $gallery.find('.car-magnify-gallery--details a');
            var index = $carDetailsSlider.find('.carousel-item.active').index();
            if (index < 0) {
                index = 0;
            }

            // Create array of image items for gallery
            var items = $links.map(function () {
                return { src: $(this).attr('href'), type: 'image' };
            }).get();
            $.magnificPopup.open({
                items: items,
                gallery: { enabled: true },
                type: 'image',
                closeBtnInside: true,
                mainClass: 'mfp-fade',
            }, index);
        });
    }

    // Compare button activation
    $(document).on('click', '.compare-btn', function () {
        if($(this).hasClass('active')){
            $(this).removeClass('active');
            $.jnoty("Car has been removed from compare list", {
                header: 'Warning',
                sticky: true,
                theme: 'jnoty-warning',
                icon: 'fa fa-check-circle'
            });

        } else {
            $(this).addClass('active');
            $.jnoty("Car has been added to compare list", {
                header: 'Success',
                sticky: true,
                theme: 'jnoty-success',
                icon: 'fa fa-check-circle'
            });
        }
    });

    // Wishlist button activation
    $(document).on('click', '.wishlist-btn', function () {
        if($(this).hasClass('active')){
            $(this).removeClass('active');
            $.jnoty("Car has been removed from wishlist list", {
                header: 'Warning',
                sticky: true,
                theme: 'jnoty-warning',
                icon: 'fa fa-check-circle'
            });

        } else {
            $(this).addClass('active');
            $.jnoty("Car has been added to wishlist list", {
                header: 'Success',
                sticky: true,
                theme: 'jnoty-success',
                icon: 'fa fa-check-circle'
            });
        }
    });


    // Header shrink while page scroll
    adjustHeader();
    doSticky();
    placedDashboard();
    $(window).on('scroll', function () {
        adjustHeader();
        doSticky();
        placedDashboard();
        updateSiteHeaderOffset();
    });

    // Header shrink while page resize
    $(window).on('resize', function () {
        adjustHeader();
        doSticky();
        placedDashboard();
        updateSiteHeaderOffset();
    });

    // Adjust header while page scroll
    function adjustHeader()
    {
        var windowWidth = $(window).width();
        if(windowWidth > 0) {
            if ($(document).scrollTop() >= 100) {
                if($('.header-shrink').length < 1) {
                    $('.sticky-header').addClass('header-shrink');
                }
                if($('.do-sticky').length < 1) {
                    $('.company-logo img').attr('src', '/static/img/logos/black-logo.png' );
                }
            }
            else {
                $('.sticky-header').removeClass('header-shrink');
                if($('.do-sticky').length < 1 && $('.fixed-header').length == 0 && $('.fixed-header2').length == 0) {
                    $('.company-logo img').attr('src', '/static/img/logos/logo.png' );
                } else {
                    $('.company-logo img').attr('src', '/static/img/logos/black-logo.png' );
                }
            }
            updateSiteHeaderOffset();
        } else {
            $('.company-logo img').attr('src', '/static/img/logos/black-logo.png' );
        }
    }

    // Make header sticky while page scroll
    function doSticky()
    {
        if ($(document).scrollTop() > 40) {
            $('.do-sticky').addClass('sticky-header');
            //$('.do-sticky').addClass('header-shrink');
        }
        else {
            $('.do-sticky').removeClass('sticky-header');
            //$('.do-sticky').removeClass('header-shrink');
        }
    }

    // Place dashboard
    function placedDashboard() {
        var headerHeight = parseInt($('.main-header').height(), 10);
        $('.dashboard').css('top', headerHeight);
    }

    // Django flash sits after fixed headers in DOM — push down by measured header height
    function updateSiteHeaderOffset() {
        var offset = 0;
        var $topHeader = $('.top-header');
        if ($topHeader.length && $topHeader.is(':visible')) {
            offset += $topHeader.outerHeight() || 0;
        }
        var $mainHeader = $('.main-header');
        if ($mainHeader.length) {
            offset += $mainHeader.outerHeight() || 0;
        }
        document.documentElement.style.setProperty(
            '--site-header-offset',
            Math.ceil(offset) + 'px'
        );
    }

    updateSiteHeaderOffset();

    // Banner slider
    (function ($) {
        //Function to animate slider captions
        function doAnimations(elems) {
            //Cache the animationend event in a variable
            var animEndEv = 'webkitAnimationEnd animationend';
            elems.each(function () {
                var $this = $(this),
                    $animationType = $this.data('animation');
                $this.addClass($animationType).one(animEndEv, function () {
                    $this.removeClass($animationType);
                });
            });
        }

        //Variables on page load
        var $myCarousel = $('#carousel-example-generic')
        var $firstAnimatingElems = $myCarousel.find('.item:first').find("[data-animation ^= 'animated']");
        //Initialize carousel
        $myCarousel.carousel();

        //Animate captions in first slide on page load
        doAnimations($firstAnimatingElems);
        //Pause carousel
        $myCarousel.carousel('pause');
        //Other slides to be animated on carousel slide event
        $myCarousel.on('slide.bs.carousel', function (e) {
            var $animatingElems = $(e.relatedTarget).find("[data-animation ^= 'animated']");
            doAnimations($animatingElems);
        });
        $('#carousel-example-generic').carousel({
            interval: 3000,
            pause: "false"
        });
    })(jQuery);

    // Page scroller initialization.
    $.scrollUp({
        scrollName: 'page_scroller',
        scrollDistance: 300,
        scrollFrom: 'top',
        scrollSpeed: 500,
        easingType: 'linear',
        animation: 'fade',
        animationSpeed: 200,
        scrollTrigger: false,
        scrollTarget: false,
        scrollText: '<i class="fa fa-chevron-up"></i>',
        scrollTitle: false,
        scrollImg: false,
        activeOverlay: false,
        zIndex: 2147483647
    });

    // Counter activation: check if counter element is visible
    function isCounterElementVisible($elementToBeChecked) {
        var TopView = $(window).scrollTop();
        var BotView = TopView + $(window).height();
        var TopElement = $elementToBeChecked.offset().top;
        var BotElement = TopElement + $elementToBeChecked.height();
        return ((BotElement <= BotView) && (TopElement >= TopView));
    }

    // Counter activation: check if counter element is visible on scroll
    $(window).on('scroll', function () {
        $(".counter").each(function () {
            var isOnView = isCounterElementVisible($(this));
            if (isOnView && !$(this).hasClass('Starting')) {
                $(this).addClass('Starting');
                $(this).prop('Counter', 0).animate({
                    Counter: $(this).text()
                }, {
                    duration: 3000,
                    easing: 'swing',
                    step: function (now) {
                        $(this).text(Math.ceil(now));
                    }
                });
            }
        });
    });


    // Range slider activation
    $(".range-slider-ui").each(function () {
        var minRangeValue = $(this).attr('data-min');
        var maxRangeValue = $(this).attr('data-max');
        var minName = $(this).attr('data-min-name');
        var maxName = $(this).attr('data-max-name');
        var unit = $(this).attr('data-unit');
        // Append range slider UI
        $(this).append("" +
            "<span class='min-value'></span> " +
            "<span class='max-value'></span>" +
            "<input class='current-min' type='hidden' name='"+minName+"'>" +
            "<input class='current-max' type='hidden' name='"+maxName+"'>"
        );

        // Initialize range slider
        $(this).slider({
            range: true,
            min: minRangeValue,
            max: maxRangeValue,
            values: [minRangeValue, maxRangeValue],
            slide: function (event, ui) {
                event = event;
                var currentMin = parseInt(ui.values[0], 10);
                var currentMax = parseInt(ui.values[1], 10);
                $(this).children(".min-value").text( currentMin + " " + unit);
                $(this).children(".max-value").text(currentMax + " " + unit);
                $(this).children(".current-min").val(currentMin);
                $(this).children(".current-max").val(currentMax);
            }
        });

        // Set current min and max values
        var currentMin = parseInt($(this).slider("values", 0), 10);
        // Set current max value
        var currentMax = parseInt($(this).slider("values", 1), 10);
        // Set current min and max values
        $(this).children(".min-value").text( currentMin + " " + unit);
        // Set current max value
        $(this).children(".max-value").text(currentMax + " " + unit);
        // Set current min value
        $(this).children(".current-min").val(currentMin);
        // Set current max value
        $(this).children(".current-max").val(currentMax);
    });

    // Bootstrap-select only on inventory sidebar (native selects on home/search — more stable)
    $('.advanced-search2 .selectpicker').selectpicker();

    // Search option's icon toggle
    $('.search-options-btn').on('click', function () {
        $('.search-section').toggleClass('show-search-area');
        $('.search-options-btn .fa').toggleClass('fa-chevron-down');
    });

    // Carousel with partner initialization
    (function () {
        $('#ourPartners').carousel({interval: 3600});
    }());

    // Carousel with partner initialization
    (function () {
        // Clone partner items
        $('.our-partners .item').each(function () {
            var itemToClone = $(this);
            for (var i = 1; i < 4; i++) {
                itemToClone = itemToClone.next();
                if (!itemToClone.length) {
                    itemToClone = $(this).siblings(':first');
                }
                itemToClone.children(':first-child').clone()
                    .addClass("cloneditem-" + (i))
                    .appendTo($(this));
            }
        });
    }());

    // Multilevel menuus
    $('[data-submenu]').submenupicker();

    // Expending/Collapsing advance search content
    $('.show-more-options').on('click', function () {
        if ($(this).find('.fa').hasClass('fa-minus-circle')) {
            $(this).find('.fa').removeClass('fa-minus-circle');
            $(this).find('.fa').addClass('fa-plus-circle');
        } else {
            $(this).find('.fa').removeClass('fa-plus-circle');
            $(this).find('.fa').addClass('fa-minus-circle');
        }
    });

    // Set video height
    var videoWidth = $('.sidebar-widget').width();
    var videoHeight = videoWidth * .61;
    $('.sidebar-widget iframe').css('height', videoHeight);


    // Megamenu activation
    $(".megamenu").on("click", function (e) {
        e.stopPropagation();
    });

    // Dropdown activation
    $('.dropdown-menu a.dropdown-toggle').on('click', function(e) {
        if (!$(this).next().hasClass('show')) {
            $(this).parents('.dropdown-menu').first().find('.show').removeClass("show");
        }
        // Get submenu
        var $subMenu = $(this).next(".dropdown-menu");
        $subMenu.toggleClass('show');

        // Hide submenu on dropdown hidden
        $(this).parents('li.nav-item.dropdown.show').on('hidden.bs.dropdown', function(e) {
            $('.dropdown-submenu .show').removeClass("show");
        });

        return false;
    });


    // Full  Page Search Activation
    $(function () {
        $('a[href="#full-page-search"]').on('click', function(event) {
            event.preventDefault();
            $('#full-page-search').addClass('open');
            $('#full-page-search > form > input[type="search"]').focus();
        });

        // Close full page search on click or keyup
        $('#full-page-search, #full-page-search button.close').on('click keyup', function(event) {
            if (event.target == this || event.target.className == 'close' || event.keyCode == 27) {
                $(this).removeClass('open');
            }
        });
    });


    // Slick Sliders
    function slickVisibleCount(instance) {
        if (
            instance.activeBreakpoint !== null
            && instance.breakpointSettings
            && instance.breakpointSettings[instance.activeBreakpoint]
            && instance.breakpointSettings[instance.activeBreakpoint].slidesToShow !== undefined
        ) {
            return instance.breakpointSettings[instance.activeBreakpoint].slidesToShow;
        }
        return instance.options.slidesToShow;
    }
    // Update slick controls: show/hide previous and next buttons
    function updateSlickControls(slider) {
        if (!slider.hasClass('slick-initialized')) {
            return;
        }
        var slick = slider.slick('getSlick');
        var visible = slickVisibleCount(slick);
        var needsNav = slick.slideCount > visible;
        slider.closest('.slick-slider-area').find('.slick-btn').toggle(needsNav);
        slider.slick('slickSetOption', 'infinite', needsNav, true);
        slider.slick('slickSetOption', 'draggable', needsNav, true);
    }

    // Initialize slick carousel
    $('.slick-carousel').each(function () {
        var slider = $(this);
        var dataSlick = slider.attr('data-slick');
        var options = {
            infinite: true,
            dots: false,
            arrows: false,
            centerMode: false,
            centerPadding: '0',
            slidesToShow: 3,
            slidesToScroll: 1,
        };
        // Set options for slick carousel
        if (dataSlick) {
            try {
                $.extend(options, JSON.parse(dataSlick));
            } catch (e) {
                // ignore invalid JSON; keep defaults
            }
        }
        // Update slick controls on breakpoint and after change
        slider.on('breakpoint afterChange', function () {
            updateSlickControls(slider);
        });

        slider.slick(options);
        // Update slick controls on window resize
        window.setTimeout(function () {
            updateSlickControls(slider);
        }, 0);
        // Add event listeners for previous and next buttons
        var $area = slider.closest('.slick-slider-area');
        $area.find('.slick-prev').off('click.slickNav').on('click.slickNav', function (e) {
            e.preventDefault();
            slider.slick('slickPrev');
        });
        // Add event listeners for next button
        $area.find('.slick-next').off('click.slickNav').on('click.slickNav', function (e) {
            e.preventDefault();
            slider.slick('slickNext');
        });
    });

    // Update slick controls on window resize
    $(window).on('resize.slickNav', function () {
        $('.slick-carousel.slick-initialized').each(function () {
            updateSlickControls($(this));
        });
    });


    // Toggle dropdown on click
    $(".dropdown.btns .dropdown-toggle").on('click', function() {
        $(this).dropdown("toggle");
        return false;
    });



    // Toggle chevron on collapse. means toggle the minus and plus icon
    function toggleChevron(e) {
        $(e.target)
            .prev('.panel-heading')
            .find(".fa")
            .toggleClass('fa-minus fa-plus');
    }
    // Add event listeners for shown and hidden collapse
    $('.panel-group').on('shown.bs.collapse', toggleChevron);
    $('.panel-group').on('hidden.bs.collapse', toggleChevron);

    // Switching Color schema
    function populateColorPlates() {
        var plateStings = '<div class="option-panel option-panel-collased">\n' +
            '    <h2>Change Color</h2>\n' +
            '    <div class="color-plate default-plate" data-color="default"></div>\n' +
            '    <div class="color-plate midnight-blue-plate" data-color="midnight-blue"></div>\n' +
            '    <div class="color-plate yellow-plate" data-color="yellow"></div>\n' +
            '    <div class="color-plate blue-plate" data-color="blue"></div>\n' +
            '    <div class="color-plate green-light-plate" data-color="green-light"></div>\n' +
            '    <div class="color-plate yellow-light-plate" data-color="yellow-light"></div>\n' +
            '    <div class="color-plate green-plate" data-color="green"></div>\n' +
            '    <div class="color-plate green-light-2-plate" data-color="green-light-2"></div>\n' +
            '    <div class="color-plate red-plate" data-color="red"></div>\n' +
            '    <div class="color-plate purple-plate" data-color="purple"></div>\n' +
            '    <div class="color-plate brown-plate" data-color="brown"></div>\n' +
            '    <div class="color-plate olive-plate" data-color="olive"></div>\n' +
            '    <div class="setting-button">\n' +
            '        <i class="fa fa-gear"></i>\n' +
            '    </div>\n' +
            '</div>';
        $('body').append(plateStings);
    }
    $(document).on('click', '.color-plate', function () {
        var name = $(this).attr('data-color');
        $('link[id="style_sheet"]').attr('href', 'css/skins/' + name + '.css');
    });

    $(document).on('click', '.setting-button', function () {
        $('.option-panel').toggleClass('option-panel-collased');
    });
});

// mCustomScrollbar (map pages only — not used on current templates)
(function ($) {
    if (!$('#map').length && !$('.map-content-sidebar').length) {
        return;
    }
    $(window).resize(function () {
        $('#map').css('height', $(this).height() - 110);
        if ($(this).width() > 768) {
            $(".map-content-sidebar").mCustomScrollbar(
                {theme: "minimal-dark"}
            );
            $('.map-content-sidebar').css('height', $(this).height() - 110);
        } else {
            $('.map-content-sidebar').mCustomScrollbar("destroy");
            $('.map-content-sidebar').css('height', '100%');
        }
    }).trigger("resize");
})(jQuery);

// Show / hide password (eye icon on account forms)
$(document).on('click', '.password-toggle-btn', function () {
    var $btn = $(this);
    var $input = $btn.closest('.password-toggle-box').find('input');
    var $icon = $btn.find('i');
    var isHidden = $input.attr('type') === 'password';
    $input.attr('type', isHidden ? 'text' : 'password');
    $icon.toggleClass('fa-eye', !isHidden).toggleClass('fa-eye-slash', isHidden);
    $btn.attr('aria-pressed', isHidden ? 'true' : 'false');
    $btn.attr('aria-label', isHidden ? 'Hide password' : 'Show password');
});

// Django flash + form alerts (.auto-dismiss-alert) — hide after 5 seconds
$(function () {
    var $alerts = $('.auto-dismiss-alert');
    if (!$alerts.length) {
        return;
    }
    window.setTimeout(function () {
        $alerts.fadeOut(400, function () {
            $(this).remove();
            var $wrap = $('.site-flash-messages');
            if ($wrap.length && !$wrap.find('.alert').length) {
                $wrap.remove();
            }
        });
    }, 5000);
});