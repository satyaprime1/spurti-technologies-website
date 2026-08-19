console.log("main.js loaded!");


// =====================================================
// COPYRIGHT YEAR
// =====================================================

const year = document.getElementById("currentYear");

if (year) {
    year.textContent = new Date().getFullYear();
}


// =====================================================
// PRODUCT SEARCH + CATEGORY FILTER
// =====================================================

const productSearch = document.getElementById("productSearch");
const productItems = document.querySelectorAll(".product-item");
const filterButtons = document.querySelectorAll(".filter-btn");
const noProducts = document.getElementById("noProducts");
const visibleProductCount = document.getElementById("visibleProductCount");

let activeCategory = "all";


function filterProducts() {

    const searchValue = productSearch
        ? productSearch.value.toLowerCase().trim()
        : "";

    let visibleProducts = 0;


    productItems.forEach(function (product) {

        const productSearchText =
    product.getAttribute("data-search").toLowerCase();

const productCategory =
    product.getAttribute("data-category");

const matchesSearch =
    productSearchText.includes(searchValue);

        const matchesCategory =
            activeCategory === "all" ||
            productCategory === activeCategory;


        if (matchesSearch && matchesCategory) {

            product.style.display = "";
            visibleProducts++;

        } else {

            product.style.display = "none";

        }

    });


    // Update product count

    if (visibleProductCount) {
        visibleProductCount.textContent = visibleProducts;
    }


    // Show / hide no products message

    if (noProducts) {

        noProducts.style.display =
            visibleProducts === 0
                ? "block"
                : "none";

    }

}


// =====================================================
// PRODUCT SEARCH
// =====================================================

if (productSearch) {

    productSearch.addEventListener(
        "input",
        filterProducts
    );

}


// =====================================================
// PRODUCT CATEGORY BUTTONS
// =====================================================

filterButtons.forEach(function (button) {

    button.addEventListener("click", function () {


        // Remove active class from all buttons

        filterButtons.forEach(function (btn) {
            btn.classList.remove("active");
        });


        // Activate clicked button

        button.classList.add("active");


        // Store selected category

        activeCategory =
            button.getAttribute("data-filter");


        // Update products

        filterProducts();

    });

});


// =====================================================
// PRODUCT FILTER FROM URL
// Example: /products?category=water-testing
// =====================================================

const urlParams =
    new URLSearchParams(window.location.search);

const categoryFromUrl =
    urlParams.get("category");


if (categoryFromUrl) {

    const matchingButton =
        document.querySelector(
            `.filter-btn[data-filter="${categoryFromUrl}"]`
        );


    if (matchingButton) {

        matchingButton.click();

    }

}


// Initial product filtering/count

if (productItems.length > 0) {
    filterProducts();
}


// =====================================================
// AUTO-FILL PRODUCT IN QUOTE FORM
// Example: /?product=Hot%20Air%20Oven#contact
// =====================================================

const selectedProduct =
    urlParams.get("product");


if (selectedProduct) {

    const productInput =
        document.getElementById("productRequirement");


    if (productInput) {

        productInput.value =
            selectedProduct;

    }

}


// =====================================================
// GALLERY FILTER
// =====================================================

const galleryFilterButtons =
    document.querySelectorAll(".gallery-filter-btn");

const galleryItems =
    document.querySelectorAll(".gallery-item");


if (galleryFilterButtons.length > 0) {

    galleryFilterButtons.forEach(function (button) {

        button.addEventListener("click", function () {

            const filter =
                button.getAttribute(
                    "data-gallery-filter"
                );


            // Remove active class

            galleryFilterButtons.forEach(function (btn) {

                btn.classList.remove("active");

            });


            // Activate selected filter

            button.classList.add("active");


            // Filter gallery

            galleryItems.forEach(function (item) {

                const category =
                    item.getAttribute(
                        "data-gallery-category"
                    );


                if (
                    filter === "all" ||
                    category === filter
                ) {

                    item.style.display = "";

                } else {

                    item.style.display = "none";

                }

            });

        });

    });

}


// =====================================================
// GALLERY LIGHTBOX
// =====================================================

const lightbox =
    document.getElementById("galleryLightbox");

const lightboxImage =
    document.getElementById("galleryLightboxImage");

const lightboxCaption =
    document.getElementById("galleryLightboxCaption");

const lightboxClose =
    document.getElementById("galleryLightboxClose");

const lightboxPrev =
    document.getElementById("galleryLightboxPrev");

const lightboxNext =
    document.getElementById("galleryLightboxNext");


const lightboxImages =
    Array.from(
        document.querySelectorAll(
            ".gallery-lightbox-image"
        )
    );


let currentImageIndex = 0;


if (lightbox && lightboxImages.length > 0) {


    // =========================
    // SHOW IMAGE
    // =========================

    function showImage(index) {

        currentImageIndex = index;

        const image =
            lightboxImages[currentImageIndex];


        if (lightboxImage) {

            lightboxImage.src = image.src;
            lightboxImage.alt = image.alt;

        }


        if (lightboxCaption) {

            lightboxCaption.textContent =
                image.alt;

        }

    }


    // =========================
    // OPEN LIGHTBOX
    // =========================

    lightboxImages.forEach(
        function (image, index) {

            image.addEventListener(
                "click",
                function () {

                    showImage(index);

                    lightbox.classList.add(
                        "active"
                    );

                    document.body.style.overflow =
                        "hidden";

                }
            );

        }
    );


    // =========================
    // CLOSE LIGHTBOX
    // =========================

    function closeLightbox() {

        lightbox.classList.remove("active");

        document.body.style.overflow = "";

    }


    if (lightboxClose) {

        lightboxClose.addEventListener(
            "click",
            closeLightbox
        );

    }


    // =========================
    // PREVIOUS IMAGE
    // =========================

    if (lightboxPrev) {

        lightboxPrev.addEventListener(
            "click",
            function () {

                currentImageIndex--;


                if (currentImageIndex < 0) {

                    currentImageIndex =
                        lightboxImages.length - 1;

                }


                showImage(currentImageIndex);

            }
        );

    }


    // =========================
    // NEXT IMAGE
    // =========================

    if (lightboxNext) {

        lightboxNext.addEventListener(
            "click",
            function () {

                currentImageIndex++;


                if (
                    currentImageIndex >=
                    lightboxImages.length
                ) {

                    currentImageIndex = 0;

                }


                showImage(currentImageIndex);

            }
        );

    }


    // =========================
    // CLICK OUTSIDE IMAGE
    // =========================

    lightbox.addEventListener(
        "click",
        function (event) {

            if (event.target === lightbox) {

                closeLightbox();

            }

        }
    );


    // =========================
    // KEYBOARD CONTROLS
    // =========================

    document.addEventListener(
        "keydown",
        function (event) {

            if (
                !lightbox.classList.contains(
                    "active"
                )
            ) {

                return;

            }


            // ESC

            if (event.key === "Escape") {

                closeLightbox();

            }


            // LEFT

            if (event.key === "ArrowLeft") {

                currentImageIndex--;


                if (currentImageIndex < 0) {

                    currentImageIndex =
                        lightboxImages.length - 1;

                }


                showImage(currentImageIndex);

            }


            // RIGHT

            if (event.key === "ArrowRight") {

                currentImageIndex++;


                if (
                    currentImageIndex >=
                    lightboxImages.length
                ) {

                    currentImageIndex = 0;

                }


                showImage(currentImageIndex);

            }

        }
    );

}