pub fn list_price(item: &str) -> Option<u32> {
    match item {
        "sleigh" => Some(250000),
        "reindeer harness" => Some(1200),
        "snow globe" => Some(25),
        _ => None,
    }
}

pub fn approve_sale(item: &str, offered: u32) -> Result<Sale, SaleError> {
    let cleaned_item = item.trim().to_lowercase();
    let user_choice = list_price(&cleaned_item);

    match user_choice {
        Some(val) => {
            let min_price = (val as f64 * 0.9).ceil() as u32;

            if offered < min_price {
                Err(SaleError::TooCheap {
                    minimum: min_price,
                    offered,
                })
            } else {
                Ok(Sale {
                    item: cleaned_item,
                    price: offered,
                })
            }
        }
        None => Err(SaleError::UnknownItem(cleaned_item)),
    }
}
